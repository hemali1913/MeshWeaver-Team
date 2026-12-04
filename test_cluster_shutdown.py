import time
from cluster_failover import ClusterFailoverOrchestrator


def test_drain_peer_queue_processes_pending_tasks():
    """
    Verifies that drain_peer_queue executes remaining queued tasks
    on a peer queue and returns the exact count of drained tasks.
    """
    orch = ClusterFailoverOrchestrator(node_id="node_alpha", peer_timeout=10.0)
    orch.register_worker_node("node_beta", "127.0.0.1", 8001)

    beta_queue = orch.peer_queues["node_beta"]
    tid1 = beta_queue.enqueue_task(lambda x: x + 10, args=(5,))
    tid2 = beta_queue.enqueue_task(lambda x: x * 3, args=(4,))

    drained = orch.drain_peer_queue("node_beta", timeout=2.0)
    assert drained == 2
    assert beta_queue.get_task_status(tid1)["status"] == "COMPLETED"
    assert beta_queue.get_task_status(tid1)["result"] == 15
    assert beta_queue.get_task_status(tid2)["status"] == "COMPLETED"
    assert beta_queue.get_task_status(tid2)["result"] == 12


def test_drain_unknown_peer_returns_zero():
    """
    Ensures draining a peer ID that has no registered queue returns 0 safely.
    """
    orch = ClusterFailoverOrchestrator(node_id="node_alpha", peer_timeout=10.0)
    assert orch.drain_peer_queue("unknown_peer", timeout=0.5) == 0


def test_shutdown_cluster_stops_workers_and_gossip():
    """
    Verifies that shutdown_cluster drains queued tasks, stops active worker threads,
    and cleanly halts a running gossip telemetry loop.
    """
    orch = ClusterFailoverOrchestrator(
        node_id="node_alpha",
        heartbeat_interval=5,
        peer_timeout=10.0,
    )
    orch.register_worker_node("node_beta", "127.0.0.1", 8001)

    beta_queue = orch.peer_queues["node_beta"]
    beta_queue.start_workers()
    orch.gossip.start_telemetry()

    assert beta_queue._is_running is True
    assert orch.gossip.is_running is True

    tid = beta_queue.enqueue_task(lambda a, b: a - b, args=(50, 18))
    time.sleep(0.2)

    total_drained = orch.shutdown_cluster(drain_timeout=1.0)
    assert total_drained >= 0
    assert beta_queue._is_running is False
    assert orch.gossip.is_running is False
    assert beta_queue.get_task_status(tid)["status"] == "COMPLETED"
    assert beta_queue.get_task_status(tid)["result"] == 32