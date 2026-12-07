"""Command-line demonstration of MeshWeaver task processing and failover.

This is a local simulation using in-process peer queues; it does not send
tasks to independent remote machines.
"""

import argparse
import json
import logging

from cluster_failover import ClusterFailoverOrchestrator
from task_queue import TaskExecutionError


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [MeshWeaverCLI] - %(levelname)s - %(message)s",
)


def sample_compute_job(x, y, multiplier=1):
    """Small deterministic task used by the local demonstration."""
    return (x + y) * multiplier


def run_cluster_demo(node_id="node_alpha", simulate_failover=True):
    """Run a local queue, stale-peer, rerouting, metrics, and shutdown demo."""
    orchestrator = ClusterFailoverOrchestrator(
        node_id=node_id,
        host="127.0.0.1",
        port=8000,
        heartbeat_interval=5,
        peer_timeout=10.0,
    )

    orchestrator.register_worker_node("node_beta", "127.0.0.1", 8001)
    orchestrator.register_worker_node("node_gamma", "127.0.0.1", 8002)

    try:
        gamma_queue = orchestrator.peer_queues["node_gamma"]
        direct_task_id = gamma_queue.enqueue_task(
            sample_compute_job,
            args=(12, 8),
            kwargs={"multiplier": 2},
        )
        direct_result = gamma_queue.process_next_task(timeout=0.5)
        logging.info(
            "Direct task %s completed with result: %s",
            direct_task_id,
            direct_result,
        )

        failover_result = None
        selected_peer = None
        failover_task_id = None

        if simulate_failover:
            orchestrator.mark_peer_stale("node_beta", age_seconds=16.0)
            selected_peer, failover_task_id = orchestrator.failover_and_enqueue(
                sample_compute_job,
                args=(15, 5),
                kwargs={"multiplier": 3},
                failed_peer_id="node_beta",
            )
            failover_result = orchestrator.peer_queues[
                selected_peer
            ].process_next_task(timeout=0.5)

        metrics = orchestrator.get_cluster_metrics()
        return {
            "direct_task": {
                "task_id": direct_task_id,
                "result": direct_result,
            },
            "failover_task": {
                "enabled": simulate_failover,
                "selected_peer": selected_peer,
                "task_id": failover_task_id,
                "result": failover_result,
            },
            "cluster_metrics": metrics,
        }
    finally:
        orchestrator.shutdown_cluster(drain_timeout=1.0)


def parse_args():
    parser = argparse.ArgumentParser(
        description="MeshWeaver local P2P task-broker demonstration"
    )
    parser.add_argument(
        "--node-id",
        default="node_alpha",
        help="Identifier for the local demonstration node",
    )
    parser.add_argument(
        "--no-failover",
        action="store_true",
        help="Run the queue demo without simulating a failed peer",
    )
    return parser.parse_args()


if __name__ == "__main__":
    arguments = parse_args()
    try:
        summary = run_cluster_demo(
            node_id=arguments.node_id,
            simulate_failover=not arguments.no_failover,
        )
        print(json.dumps(summary, indent=2))
    except (TaskExecutionError, RuntimeError, ValueError) as error:
        logging.error("MeshWeaver demonstration failed: %s", error)
        raise SystemExit(1) from error
