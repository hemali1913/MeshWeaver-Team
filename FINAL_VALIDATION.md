# MeshWeaver — Final Project Validation

## Project Overview

MeshWeaver is a Python-based peer-to-peer (P2P) asynchronous task-broker prototype. It brings together UDP communication, node discovery, DHT-style routing, CPU-aware task assignment, task queues, serialization, monitoring, failover demonstrations, and TLS helpers for TCP connections.

## Integrated Project Areas

| Area | Main files | Purpose |
|---|---|---|
| Network communication | `network/network_client.py`, `network/network_server.py` | UDP message exchange and PING/PONG |
| Node discovery | `node_discovery.py` | JOIN and node information exchange |
| DHT and routing table | `dht_node.py`, `routing_table.py` | Node IDs, XOR distance, and node records |
| CPU-aware task routing | `task_router.py` | Online-node selection using recorded CPU load |
| Task processing | `task_queue.py`, `task_serializer.py` | Queueing, serialization, execution, and retries |
| Monitoring and reliability | `routing/heartbeat_monitor.py`, `gossip_protocol.py`, `cluster_failover.py` | Peer status and local failover demonstrations |
| Security helpers | `security/security_tls.py` | TLS helpers for TCP connections |
| Dashboard and audits | `dashboard_cli.py`, `discovery/mesh_audit.py`, `routing/mesh_execution_test.py` | Project overview and validation utilities |

## Final Validation Checklist

Mark an item complete only after running the corresponding check in the integrated environment.

- [ ] Python syntax compilation completes successfully.
- [ ] UDP server and client exchange the expected messages.
- [ ] Node discovery handles JOIN requests and responses.
- [ ] DHT node IDs and XOR-distance calculations behave as expected.
- [ ] Routing-table add, lookup, and duplicate handling work.
- [ ] Task router selects an eligible online node using recorded CPU load.
- [ ] Offline-node handling and fallback behaviour are checked.
- [ ] Task serialization and deserialization are checked with trusted test data.
- [ ] Task queue execution, status tracking, and retry behaviour are checked.
- [ ] Heartbeat, gossip, and failover demonstrations are checked.
- [ ] TLS helper validation tests are run with appropriate test certificates.
- [ ] The CLI dashboard opens and its module checks are reviewed.
- [ ] The automated test suite is run and failures are documented.

## Run Commands

Install dependencies:

```powershell
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

Open the project dashboard:

```powershell
python dashboard_cli.py
```

Run the cluster/failover demonstration:

```powershell
python meshweaver_cli.py
```

Run automated tests:

```powershell
python -m pytest -q
```

## Known Scope and Limitations

- This repository is an educational prototype, not a production-ready distributed broker.
- The serializer uses `cloudpickle`; therefore, the project is not strictly zero-dependency.
- Never deserialize payloads from untrusted sources.
- TLS helpers protect TCP connections; they do not encrypt the existing UDP messages.
- Gossip and failover components include local/simulated behaviour and do not constitute a complete multi-machine cluster.
- CPU-based routing uses recorded CPU-load values; automatic live CPU sampling is not fully integrated.

## Team

- **Hemali Kachhad** — Team Lead; DHT, node discovery, task routing, integration, and CLI dashboard
- **Stuti** — Task queue, serialization, gossip, rerouting, and cluster failover
- **Priyanka** — Networking, heartbeat monitoring, TLS helpers, and security tests
- **Babu Reddy** — Mesh auditing, execution checks, serialization tests, and compatibility audits

---

**Prepared by:** Hemali Kachhad  
**Project:** MeshWeaver — Zero-Dependency P2P Async Task Broker (prototype)
