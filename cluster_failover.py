import logging
import time
from gossip_protocol import GossipNode
from reroute_task import TaskRouter, TaskRoutingError
from task_queue import TaskQueueManager
from task_serializer import deserialize_task

logging.basicConfig(level=logging.INFO, format='%(asctime)s - [ClusterFailover] - %(levelname)s - %(message)s')


class ClusterFailoverOrchestrator:
    """
    Connects GossipNode peer telemetry, TaskRouter failover selection,
    and TaskQueueManager execution to reroute tasks away from failed peers.
    """
    def __init__(self, node_id, host="127.0.0.1", port=8000, heartbeat_interval=5, peer_timeout=15.0):
        self.node_id = node_id
        self.peer_timeout = peer_timeout
        self.gossip = GossipNode(node_id=node_id, host=host, port=port, heartbeat_interval=heartbeat_interval)
        self.router = TaskRouter(local_node_id=node_id)
        self.peer_queues = {
            node_id: TaskQueueManager(worker_id=f"{node_id}_queue")
        }
        self.failover_events = []

    def register_worker_node(self, peer_id, host, port):
        """Registers a peer in gossip telemetry and initializes its local task queue."""
        self.gossip.register_peer(peer_id, host, port)
        if peer_id not in self.peer_queues:
            self.peer_queues[peer_id] = TaskQueueManager(worker_id=f"{peer_id}_queue")
        logging.info(f"[{self.node_id}] Registered worker node '{peer_id}' ({host}:{port})")

    def mark_peer_stale(self, peer_id, age_seconds=20.0):
        """
        Helper to simulate a peer missing heartbeats for age_seconds
        so stale peer detection and failover can be tested deterministically.
        """
        if peer_id in self.gossip.peers:
            self.gossip.peers[peer_id]["last_seen"] = time.time() - age_seconds
            logging.warning(f"[{self.node_id}] Marked peer '{peer_id}' stale by {age_seconds}s")

    def detect_stale_peers(self):
        """Returns peer_ids whose last_seen timestamp exceeds peer_timeout."""
        now = time.time()
        stale = [
            peer_id for peer_id, meta in self.gossip.peers.items()
            if (now - meta["last_seen"]) > self.peer_timeout
        ]
        if stale:
            logging.warning(f"[{self.node_id}] Detected stale peers: {stale}")
        return stale

    def failover_and_enqueue(self, func, args=None, kwargs=None, failed_peer_id=None):
        """
        Selects a healthy peer (excluding failed_peer_id and stale peers),
        serializes the task via TaskRouter, unpacks it, and enqueues it on the target queue.
        """
        stale_peers = set(self.detect_stale_peers())
        healthy_peers = {
            peer_id: meta for peer_id, meta in self.gossip.peers.items()
            if peer_id not in stale_peers and peer_id != failed_peer_id
        }

        if self.node_id != failed_peer_id:
            healthy_peers[self.node_id] = {"host": self.gossip.host, "port": self.gossip.port}

        target_peer, payload = self.router.reroute_task(
            func,
            args=args,
            kwargs=kwargs,
            active_peers=healthy_peers,
            failed_peer_id=failed_peer_id,
        )

        if target_peer not in self.peer_queues:
            self.peer_queues[target_peer] = TaskQueueManager(worker_id=f"{target_peer}_queue")

        fn, unpacked_args, unpacked_kwargs = deserialize_task(payload)
        task_id = self.peer_queues[target_peer].enqueue_task(fn, args=unpacked_args, kwargs=unpacked_kwargs)

        self.failover_events.append({
            "timestamp": time.time(),
            "failed_peer": failed_peer_id,
            "target_peer": target_peer,
            "task_id": task_id,
        })
        logging.info(f"[{self.node_id}] Enqueued rerouted task '{task_id}' onto '{target_peer}'")
        return target_peer, task_id

    def retry_failed_across_cluster(self):
        """Triggers retry_failed_task across all registered peer queues and returns total re-queued."""
        requeued_total = 0
        for peer_id, qm in self.peer_queues.items():
            failed_ids = qm.list_tasks_by_status("FAILED")
            for tid in failed_ids:
                if qm.retry_failed_task(tid):
                    requeued_total += 1
                    logging.info(f"[{self.node_id}] Re-queued failed task '{tid}' on '{peer_id}'")
        return requeued_total

    def get_cluster_metrics(self):
        """Aggregates task counts by status across all queues plus failover and peer stats."""
        summary = {"QUEUED": 0, "RUNNING": 0, "COMPLETED": 0, "FAILED": 0}
        for qm in self.peer_queues.values():
            for status in summary:
                summary[status] += len(qm.list_tasks_by_status(status))

        stale_peers = self.detect_stale_peers()
        return {
            "node_id": self.node_id,
            "registered_queues": list(self.peer_queues.keys()),
            "stale_peers": stale_peers,
            "failover_count": len(self.failover_events),
            "reroute_count": len(self.router.reroute_history),
            "task_counts": summary,
        }

    def drain_peer_queue(self, peer_id, timeout=2.0):
        """
        Processes remaining queued tasks on a specific peer queue up to timeout
        and returns the number of tasks drained.
        """
        qm = self.peer_queues.get(peer_id)
        if not qm:
            logging.warning(f"[{self.node_id}] No queue found for peer '{peer_id}' to drain.")
            return 0

        drained_count = 0
        deadline = time.time() + timeout
        while time.time() < deadline:
            if qm._queue.empty():
                break
            try:
                qm.process_next_task(timeout=0.1)
                drained_count += 1
            except Exception as exc:
                logging.error(f"[{self.node_id}] Error draining task on '{peer_id}': {exc}")
                drained_count += 1

        logging.info(f"[{self.node_id}] Drained {drained_count} task(s) from '{peer_id}' queue.")
        return drained_count

    def shutdown_cluster(self, drain_timeout=2.0):
        """
        Drains pending tasks across registered queues, stops background workers,
        and halts the gossip telemetry loop cleanly.
        """
        total_drained = 0
        for peer_id, qm in self.peer_queues.items():
            total_drained += self.drain_peer_queue(peer_id, timeout=drain_timeout)
            qm.stop_workers()

        if self.gossip.is_running:
            self.gossip.stop_telemetry()

        logging.info(
            f"[{self.node_id}] Cluster shutdown complete. Total drained tasks: {total_drained}"
        )
        return total_drained


if __name__ == "__main__":
    def compute_power(base, exp):
        return base ** exp

    orchestrator = ClusterFailoverOrchestrator(node_id="node_alpha", peer_timeout=10.0)
    orchestrator.register_worker_node("node_beta", "127.0.0.1", 8001)
    orchestrator.register_worker_node("node_gamma", "127.0.0.1", 8002)

    orchestrator.mark_peer_stale("node_beta", age_seconds=15.0)

    try:
        chosen_peer, tid = orchestrator.failover_and_enqueue(
            compute_power, args=(3, 4), failed_peer_id="node_beta"
        )
        result = orchestrator.peer_queues[chosen_peer].process_next_task(timeout=0.5)
        print(f"Failover succeeded -> Peer: {chosen_peer}, Task ID: {tid}, Result: {result}")

        # Enqueue an extra task on the chosen peer to verify queue draining on shutdown
        extra_tid = orchestrator.peer_queues[chosen_peer].enqueue_task(
            compute_power, args=(2, 5)
        )
        print("Queued extra task before shutdown:", extra_tid)
        print("Cluster Metrics:", orchestrator.get_cluster_metrics())

        drained = orchestrator.shutdown_cluster(drain_timeout=1.0)
        print("Drained tasks on shutdown:", drained)
        print("Extra task status after drain:", orchestrator.peer_queues[chosen_peer].get_task_status(extra_tid))
    except TaskRoutingError as err:
        print("Failover failed:", err)