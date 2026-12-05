import argparse
import json
import logging
from cluster_failover import ClusterFailoverOrchestrator
from task_queue import TaskExecutionError

logging.basicConfig(level=logging.INFO, format='%(asctime)s - [MeshWeaverCLI] - %(levelname)s - %(message)s')


def sample_compute_job(x, y, multiplier=1):
    """Sample workload function used for CLI smoke runs and failover demos."""
    return (x + y) * multiplier


def run_cluster_demo(node_id="node_alpha", simulate_failover=True):
    """
    Runs an end-to-end MeshWeaver cluster workflow:
    1. Registers worker peers
    2. Enqueues tasks (with optional stale-peer failover)
    3. Executes queued work & checks retries
    4. Prints cluster metrics and performs graceful shutdown
    """
    orchestrator = ClusterFailoverOrchestrator(
        node_id=node_id,
        host="127.0.0.1",
        port=8000,
        heartbeat_interval=5,
        peer_timeout=10.0,
    )
    orchestrator.register_worker_node("node_beta", "127.0.0.1", 8001)
    orchestrator.register_worker_node("node_gamma", "127.0.0.1", 8002)

    # Enqueue a standard task on node_gamma
    gamma_queue = orchestrator.peer_queues["node_gamma"]
    direct_tid = gamma_queue.enqueue_task(sample_compute_job, args=(12, 8), kwargs={"multiplier": 2})
    direct_result = gamma_queue.process_next_task(timeout=0.5)
    logging.info(f"Direct task '{direct_tid}' completed with result: {direct_result}")

    # Optionally simulate stale peer and reroute task via failover
    if simulate_failover:
        orchestrator.mark_peer_stale("node_beta", age_seconds=16.0)
        chosen_peer, failover_tid = orchestrator.failover_and_enqueue(
            sample_compute_job,
            args=(15, 5),
            kwargs={"multiplier": 3},
            failed_peer_id="node_beta",
        )
        failover_result = orchestrator.peer_queues[chosen_peer].process_next_task(timeout=0.5)
        logging.info(
            f"Failover task '{failover_tid}' rerouted to '{chosen_peer}' -> result: {failover_result}"
        )

    # Trigger any eligible retries across cluster queues
    requeued_count = orchestrator.retry_failed_across_cluster()
    logging.info(f"Cross-cluster retry sweep re-queued {requeued_count} task(s).")

    metrics = orchestrator.get_cluster_metrics()
    drained = orchestrator.shutdown_cluster(drain_timeout=1.0)

    return {
        "metrics": metrics,
        "drained_on_shutdown": drained,
    }


def parse_args():
    parser = argparse.ArgumentParser(description="MeshWeaver P2P Async Task Broker CLI")
    parser.add_argument("--node-id", default="node_alpha", help="Local orchestrator node ID")
    parser.add_argument(
        "--no-failover",
        action="store_true",
        help="Skip stale-peer failover simulation during demo run",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    try:
        summary = run_cluster_demo(
            node_id=args.node_id,
            simulate_failover=not args.no_failover,
        )
        print(json.dumps(summary, indent=2))
    except TaskExecutionError as exc:
        logging.error(f"CLI run failed with task execution error: {exc}")
        raise SystemExit(1)