# MeshWeaver

### Peer-to-Peer (P2P) Asynchronous Task Broker — Python Prototype

MeshWeaver is a collaborative Python project that explores how peer nodes can discover one another, exchange lightweight control messages, route tasks using recorded CPU-load information, execute queued work, and demonstrate recovery behaviour when a peer becomes unavailable.

The repository combines UDP networking, DHT-style node identifiers and XOR distance, routing tables, task queues, serialization, heartbeat monitoring, gossip-style telemetry, local failover demonstrations, TLS helpers for TCP connections, command-line tools, and automated tests.

[![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-blue?logo=python)](https://www.python.org/)
[![Asyncio](https://img.shields.io/badge/Networking-asyncio%20%2B%20UDP-informational)](https://docs.python.org/3/library/asyncio.html)
[![Tests](https://img.shields.io/badge/Tests-pytest-blue)](https://pytest.org/)
[![CI](https://github.com/hemali1913/MeshWeaver-Team/actions/workflows/ci.yml/badge.svg)](https://github.com/hemali1913/MeshWeaver-Team/actions/workflows/ci.yml)

> **Project scope:** This is an educational prototype, not a production-ready distributed task broker. Some peer, gossip, CPU-routing, and failover behaviour is simulated locally. The task serializer uses `cloudpickle`, so the project is not zero-dependency.

---

## Contents

- [1. Project at a glance](#1-project-at-a-glance)
- [2. Problem and objectives](#2-problem-and-objectives)
- [3. Features and modules](#3-features-and-modules)
- [4. Architecture and workflow](#4-architecture-and-workflow)
- [5. Technology stack](#5-technology-stack)
- [6. Repository structure](#6-repository-structure)
- [7. Setup and installation](#7-setup-and-installation)
- [8. Run the project](#8-run-the-project)
- [9. Testing and validation](#9-testing-and-validation)
- [10. Team and contributions](#10-team-and-contributions)
- [11. Design notes and limitations](#11-design-notes-and-limitations)
- [12. Future improvements](#12-future-improvements)

## 1. Project at a glance

| Item | Details |
|---|---|
| Project name | MeshWeaver |
| Project type | Peer-to-peer asynchronous task-broker prototype |
| Language | Python |
| Networking | UDP with `asyncio` |
| Task processing | Queue, worker, execution status, and retry logic |
| Node model | DHT-style node IDs and XOR distance |
| Scheduling | CPU-load-aware selection using recorded values |
| Reliability demo | Heartbeat/gossip data and local failover simulation |
| Security helpers | TLS context helpers for TCP |
| Tests | pytest and Python's standard test utilities |
| Entry points | `dashboard_cli.py`, `meshweaver_cli.py` |

## 2. Problem and objectives

In a distributed computing environment, work may need to be shared across multiple nodes. A system must be able to identify peers, exchange messages, keep track of node information, decide where work should be assigned, and respond when a selected peer is unavailable.

MeshWeaver is a learning implementation that brings these concepts together in one Python repository.

**Main objectives**

1. Explore asynchronous communication between nodes using UDP.
2. Represent nodes with identifiers and calculate XOR distance.
3. Maintain node records in a routing table.
4. Select an eligible node using recorded CPU-load values.
5. Queue and execute Python tasks while tracking their status.
6. Serialize task callables and arguments for controlled local transfer.
7. Monitor peer availability and demonstrate task rerouting.
8. Provide command-line demonstrations, audit utilities, documentation, and automated tests.

## 3. Features and modules

| Feature | Main files | What it does |
|---|---|---|
| UDP server and client | `network/network_server.py`, `network/network_client.py` | Exchanges JSON control messages over UDP |
| PING/PONG | `network/` | Checks whether the local UDP server responds |
| JOIN discovery | `network/network_server.py`, `node_discovery.py` | Demonstrates bootstrap-node information exchange |
| DHT-style node | `dht_node.py` | Creates node IDs and calculates XOR distance |
| Routing table | `routing_table.py` | Stores and looks up known node records |
| CPU-aware task routing | `task_router.py` | Selects an online node using recorded CPU-load values |
| Task queue | `task_queue.py` | Enqueues, executes, tracks, and retries tasks |
| Task serialization | `task_serializer.py` | Serializes task callables and arguments with cloudpickle |
| Task rerouting | `reroute_task.py` | Selects an alternate peer for a task |
| Heartbeat monitoring | `routing/heartbeat_monitor.py` | Checks peer reachability using heartbeat messages |
| Gossip-style telemetry | `gossip_protocol.py` | Maintains local peer information and heartbeat-style telemetry |
| Cluster failover | `cluster_failover.py` | Demonstrates stale-peer handling and local queue hand-off |
| TLS helpers | `security/security_tls.py` | Provides TLS context helpers for TCP connections |
| DHT audit | `discovery/mesh_audit.py` | Checks node IDs and XOR-distance properties |
| Execution and compatibility audits | `routing/`, `serializer_test.py` | Exercises task routing and serialization behaviour |
| CLI dashboard | `dashboard_cli.py` | Shows project information, module availability, and a routing demo |
| Cluster CLI | `meshweaver_cli.py` | Runs a local task-processing and failover demonstration |

## 4. Architecture and workflow

### High-level architecture

```text
                         MESHWEAVER
                             |
          +------------------+------------------+
          |                  |                  |
      Networking         Node layer         Task system
          |                  |                  |
      UDP client          DHT node           Task router
      UDP server          Node discovery     Task queue
      PING / PONG         Routing table      Serializer
      JOIN messages       XOR distance       Retry handling
          |                  |                  |
          +------------------+------------------+
                             |
                  Monitoring and reliability
                             |
                  Heartbeat / Gossip telemetry
                  Local cluster failover demo
                             |
                   Security and validation
                             |
                    TLS helpers for TCP
                    Audit scripts and tests
                    CLI dashboard
```

### Typical task workflow

1. A node is represented by its node ID and network details.
2. The routing table stores known node records.
3. The task router considers registered nodes and their recorded online status and CPU-load values.
4. A task is serialized and placed into a task queue.
5. A worker retrieves the task, deserializes it, executes it, and updates its status.
6. If a task fails, retry logic can re-queue it within the configured retry limit.
7. The local failover demonstration marks a peer stale and selects another eligible peer for a queue hand-off.

**Important:** The current failover demonstration transfers work between in-process queues. It does not prove remote task execution across independent machines.

## 5. Technology stack

- **Python** — application and module implementation.
- **asyncio** — asynchronous UDP networking.
- **socket / UDP** — datagram communication and discovery experiments.
- **JSON** — network control-message format.
- **threading and queue** — task worker and queue management.
- **cloudpickle** — serialization of Python callables and arguments.
- **ssl** — TLS context helpers for TCP.
- **pytest** — automated test execution.
- **Git and GitHub** — team collaboration, version control, and CI.

## 6. Repository structure

```text
MeshWeaver-Team/
├── .github/
│   └── workflows/
│       └── ci.yml
├── dashboard_cli.py
├── meshweaver_cli.py
├── FINAL_VALIDATION.md
├── dht_node.py
├── node_discovery.py
├── routing_table.py
├── task_router.py
├── task_queue.py
├── task_serializer.py
├── reroute_task.py
├── gossip_protocol.py
├── cluster_failover.py
├── serializer_test.py
├── requirements.txt
├── requirements-dev.txt
├── discovery/
│   └── mesh_audit.py
├── network/
│   ├── __init__.py
│   ├── network_client.py
│   ├── network_server.py
│   ├── network_test_client.py
│   └── network_extended_audit.py
├── routing/
│   ├── __init__.py
│   ├── heartbeat_monitor.py
│   ├── mesh_execution_test.py
│   └── serializer_reroute_compatibility_audit.py
├── security/
│   ├── __init__.py
│   └── security_tls.py
├── tests/
│   ├── test_heartbeat_monitor.py
│   ├── test_network_client.py
│   ├── test_network_integration.py
│   ├── test_network_server.py
│   ├── test_security_tls.py
│   ├── test_security_tls_certificates.py
│   ├── test_security_tls_options.py
│   ├── test_security_tls_validation.py
│   └── test_task_router_audit.py
├── test_cluster_failover.py
├── test_cluster_shutdown.py
├── test_gossip_protocol.py
├── test_node_discovery.py
├── test_reroute_integration.py
├── test_routing_table.py
├── test_task_queue.py
├── test_task_queue_retries.py
├── test_task_serializer.py
├── test_task_serializer_advanced.py
└── docs/
    ├── security_tls.md
    ├── week1_server_documentation.md
    └── weekly_audit_reports.md
```

## 7. Setup and installation

### Prerequisites

- Python 3.11 or 3.12 (the configured CI matrix)
- pip
- Git

### Step 1 — Clone the repository

```bash
git clone https://github.com/hemali1913/MeshWeaver-Team.git
cd MeshWeaver-Team
```

### Step 2 — Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install dependencies

Runtime dependency:

```bash
python -m pip install -r requirements.txt
```

Test dependency:

```bash
python -m pip install -r requirements-dev.txt
```

The development requirements file includes the runtime requirements and pytest.

## 8. Run the project

Run commands from the repository root.

### A. Start the UDP server

Open Terminal 1:

```bash
python -m network.network_server
```

The default server address is `127.0.0.1:5000`. You can override it with `MESHWEAVER_SERVER_IP` and `MESHWEAVER_SERVER_PORT`.

### B. Start the UDP client

Open Terminal 2:

```bash
python -m network.network_client
```

The client sends a PING message and expects a PONG response.

### C. Run node discovery

With the UDP server running:

```bash
python node_discovery.py
```

### D. Open the project dashboard

```bash
python dashboard_cli.py
```

The dashboard provides a project overview, team information, module availability checks, and a CPU-based task-routing demonstration.

### E. Run the local cluster/failover demonstration

```bash
python meshweaver_cli.py
```

This runs a local task queue, simulates a stale peer, demonstrates rerouting, and prints cluster metrics. It is a local simulation rather than a multi-machine deployment.

To skip the simulated failover:

```bash
python meshweaver_cli.py --no-failover
```

### F. Run audit utilities

```bash
python -m discovery.mesh_audit
python routing/mesh_execution_test.py
python routing/serializer_reroute_compatibility_audit.py
python serializer_test.py
```

For the extended UDP audit, first start the UDP server in another terminal, then run:

```bash
python -m network.network_extended_audit
```

## 9. Testing and validation

Run the complete automated test suite:

```bash
python -m pytest -q
```

For detailed test names:

```bash
python -m pytest -v
```

Compile Python files:

```bash
python -m compileall -q .
```

### Continuous integration

The GitHub Actions workflow in `.github/workflows/ci.yml` runs on pushes and pull requests targeting `main`. It installs the project and development dependencies, compiles the Python files, and runs pytest on Python 3.11 and 3.12.

[View workflow runs](https://github.com/hemali1913/MeshWeaver-Team/actions)

Historical weekly audit notes are collected in [docs/weekly_audit_reports.md](docs/weekly_audit_reports.md). Those reports describe the checks recorded at the time; always use the latest Actions run and a fresh local test run as the source of truth for the current repository state.

## 10. Team and contributions

The project was developed collaboratively, with members working on separate branches and contributing modules, tests, documentation, and integration work.

### Hemali Kachhad — Team Lead and Integration

- Coordinated team tasks and repository integration.
- Worked on DHT node representation and XOR-distance logic.
- Contributed node discovery and routing-table implementation.
- Developed CPU-aware task-routing behaviour and related checks.
- Integrated project modules and prepared the command-line dashboard.
- Maintained the main branch, project documentation, and final integration.

### Stuti — Task Queue and Cluster Workflow

- Contributed task queue and worker execution functionality.
- Worked on task serialization and deserialization.
- Added task status tracking and retry behaviour.
- Contributed rerouting, gossip-style telemetry, and cluster failover modules.
- Added tests for queue processing, retries, serialization, gossip, rerouting, and failover.

### Priyanka — Networking and Security

- Contributed UDP client/server networking.
- Worked on message validation and network communication tests.
- Contributed heartbeat monitoring.
- Added TLS helpers for TCP connections.
- Prepared security documentation and TLS validation tests.

### Babu Reddy — Testing and Auditing

- Contributed mesh and task-router audit utilities.
- Prepared UDP network test and extended audit scripts.
- Worked on serializer and reroute compatibility checks.
- Prepared weekly testing and final audit reports.

## 11. Design notes and limitations

1. **Prototype status:** MeshWeaver is a learning project and is not production-ready.
2. **Serialization safety:** Never deserialize task payloads from untrusted sources. Pickle-based serialization formats can execute code during deserialization.
3. **UDP security:** TLS helpers protect TCP connections only. They do not encrypt UDP messages. A secure UDP design would need DTLS or another suitable protocol.
4. **Failover scope:** The current cluster orchestrator demonstrates stale-peer selection and queue hand-off in local process memory. It does not implement complete remote worker execution.
5. **Gossip scope:** The current gossip module maintains local peer telemetry/simulation; it is not a complete network-wide gossip protocol.
6. **CPU metrics:** The router uses CPU-load values supplied to it. Automatic live CPU and memory monitoring is not fully integrated.
7. **DHT scope:** Node IDs, XOR distance, routing-table storage, and a bootstrap JOIN flow are implemented as a DHT-style prototype, not a complete Kademlia implementation.
8. **TLS configuration:** Real certificate and key files must be supplied for TLS use. Never commit private keys or production credentials.
9. **Network defaults:** UDP examples use localhost by default. Multi-machine testing requires explicit network configuration and firewall rules.

## 12. Future improvements

- Implement authenticated peer discovery and network-wide gossip.
- Add real remote task transport and execution across independent worker processes.
- Connect live CPU and memory metrics to task scheduling.
- Add secure UDP transport using DTLS or an equivalent design.
- Extend the DHT routing and lookup workflow toward a complete Kademlia implementation.
- Expand CI with linting, type checks, coverage, and platform testing.
- Add deployment configuration, structured logs, and operational monitoring.

## License

No license has been selected in this repository. Add a license before redistributing the project as open-source software.

## Acknowledgements

Developed collaboratively by **Hemali Kachhad, Stuti, Priyanka, and Babu Reddy** through weekly implementation, testing, documentation, and integration.

**Project Lead:** Hemali Kachhad

---

*MeshWeaver — learning, building, and connecting distributed systems one node at a time.*
