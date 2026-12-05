import pytest
from cluster_failover import ClusterFailoverOrchestrator
from reroute_task import TaskRoutingError
from task_queue import TaskExecutionError


def test_failover_skips_stale_peer_and_executes_task():
    """
    Verifies that stale peers are detected and excluded so tasks
    reroute to a healthy peer queue and execute cleanly.
    """
    orch = ClusterFailoverOrchestrator(node_id="node_alpha", peer_timeout=10.0)
    orch.register_worker_node("node_beta", "127.0.0.1", 8001)
    orch.register_worker_node("node_gamma", "127.0.0.1", 8002)

    orch.mark_peer_stale("node_beta", age_seconds=20.0)
    assert "node_beta" in orch.detect_stale_peers()

    target_peer, task_id = orch.failover_and_enqueue(
        lambda x, y: (x * 10) + y,
        args=(4, 5),
        failed_peer_id="node_beta",
    )

    assert target_peer == "node_gamma"
    result = orch.peer_queues[target_peer].process_next_task(timeout=0.5)
    assert result == 45

    status = orch.peer_queues[target_peer].get_task_status(task_id)
    assert status["status"] == "COMPLETED"
    assert status["result"] == 45


def test_retry_failed_across_cluster_and_metrics():
    """
    Verifies cross-queue retry sweeps and cluster-wide metrics aggregation
    across COMPLETED, FAILED, and QUEUED tasks.
    """
    orch = ClusterFailoverOrchestrator(node_id="node_alpha", peer_timeout=10.0)
    orch.register_worker_node("node_beta", "127.0.0.1", 8001)

    beta_queue = orch.peer_queues["node_beta"]
    beta_queue.max_retries = 2

    ok_tid = beta_queue.enqueue_task(lambda n: n + 2, args=(8,))
    fail_tid = beta_queue.enqueue_task(lambda: (_ for _ in ()).throw(RuntimeError("Disk busy")))

    beta_queue.process_next_task(timeout=0.5)
    with pytest.raises(TaskExecutionError):
        beta_queue.process_next_task(timeout=0.5)

    metrics_before = orch.get_cluster_metrics()
    assert metrics_before["task_counts"]["COMPLETED"] == 1
    assert metrics_before["task_counts"]["FAILED"] == 1

    requeued = orch.retry_failed_across_cluster()
    assert requeued == 1
    assert beta_queue.get_task_status(fail_tid)["status"] == "QUEUED"
    assert ok_tid in beta_queue.list_tasks_by_status("COMPLETED")


def test_failover_raises_when_no_healthy_nodes_remain():
    """
    Ensures TaskRoutingError is raised when all peers are stale and
    the local node is excluded as failed.
    """
    orch = ClusterFailoverOrchestrator(node_id="node_alpha", peer_timeout=5.0)
    orch.register_worker_node("node_beta", "127.0.0.1", 8001)
    orch.mark_peer_stale("node_beta", age_seconds=12.0)

    with pytest.raises(TaskRoutingError):
        orch.failover_and_enqueue(
            lambda: "noop",
            failed_peer_id="node_alpha",
        )