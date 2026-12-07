# MeshWeaver

### Peer-to-Peer (P2P) Asynchronous Task Broker

**A collaborative Python project for peer discovery, task routing, queue management, and failure-handling experiments.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![Networking](https://img.shields.io/badge/Networking-UDP-informational)](https://docs.python.org/3/library/asyncio.html)
[![Async](https://img.shields.io/badge/Asyncio-Enabled-success)](https://docs.python.org/3/library/asyncio.html)
[![CI](https://github.com/hemali1913/MeshWeaver-Team/actions/workflows/ci.yml/badge.svg)](https://github.com/hemali1913/MeshWeaver-Team/actions/workflows/ci.yml)

> **Project note:** The repository is a learning/prototype implementation. Some components simulate cluster behaviour locally; it is not yet a production-ready distributed broker. The task serializer uses `cloudpickle`, so the project is not strictly zero-dependency.

---

## Contents

- [Overview](#overview)
- [Core Features](#core-features)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Repository Structure](#repository-structure)
- [Team and Contributions](#team-and-contributions)
- [Getting Started](#getting-started)
- [Running the Project](#running-the-project)
- [Testing](#testing)
- [Implementation Notes and Limitations](#implementation-notes-and-limitations)
- [Future Improvements](#future-improvements)

## Overview

MeshWeaver explores how nodes in a peer-to-peer network can discover one another, track node information, distribute tasks, and respond to failures.

The project brings together networking, DHT-style node identification, CPU-aware task assignment, task serialization, queue processing, heartbeat monitoring, and audit/testing utilities.

The current networking examples are configured for localhost by default. They can be adapted for LAN experiments by configuring the server address and firewall appropriately.

## Core Features

| Component | Purpose |
|---|---|
| UDP networking | Exchange JSON control messages between nodes |
| PING/PONG | Check basic server reachability |
| JOIN discovery | Request bootstrap-node information |
| DHT node | Generate 160-bit node identifiers and calculate XOR distance |
| Routing table | Store and manage known node records |
| CPU-aware task router | Select an online node with the lowest recorded CPU load |
| Task queue | Queue, execute, track, and retry callable tasks |
| Task serialization | Convert task payloads to bytes and restore them |
| Heartbeat monitor | Check peer availability through UDP PING/PONG |
| Gossip telemetry | Maintain a local peer registry and simulated heartbeat telemetry |
| Cluster failover | Demonstrate fallback selection and local queue hand-off |
| TLS helpers | Provide verified TLS helpers for TCP connections |
| CLI dashboard | Show project information, module availability, and a routing demo |
| Audit utilities | Check DHT nodes, task routing, and serializer compatibility |

## Architecture

```text
                  MeshWeaver
                      |
       +--------------+--------------+
       |              |              |
   Networking       DHT          Task System
       |              |              |
   UDP Client     DHT Node       Task Router
   UDP Server     Node Discovery Task Queue
   PING/PONG      Routing Table   Serializer
   JOIN                           Retry
       |                           |
       +-------------+-------------+
                     |
             Monitoring & Reliability
                     |
             Heartbeat Monitor
             Gossip Telemetry
             Cluster Failover
             TLS-over-TCP Helpers
                     |
               Audit & Dashboard
```

## Technology Stack

- **Python** — core implementation
- **asyncio** — asynchronous UDP/TCP networking
- **socket** — UDP discovery and local socket tests
- **JSON** — control-message encoding
- **threading / queue** — task worker and queue processing
- **cloudpickle** — serializing Python callables and arguments
- **ssl** — TLS context and secure TCP helper functions
- **pytest / unittest** — automated testing
- **Git and GitHub** — team collaboration and version control

## Repository Structure

```text
MeshWeaver-Team/
├── .github/workflows/ci.yml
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
├── requirements.txt
├── requirements-dev.txt
├── network/
│   ├── __init__.py
│   ├── network_client.py
│   ├── network_server.py
│   └── network_test_client.py
├── routing/
│   ├── __init__.py
│   ├── heartbeat_monitor.py
│   ├── mesh_execution_test.py
│   └── serializer_reroute_compatibility_audit.py
├── security/
│   ├── __init__.py
│   └── security_tls.py
├── discovery/
│   └── mesh_audit.py
├── tests/
│   ├── test_network_client.py
│   ├── test_network_server.py
│   ├── test_network_integration.py
│   ├── test_heartbeat_monitor.py
│   ├── test_security_tls.py
│   ├── test_security_tls_certificates.py
│   ├── test_security_tls_validation.py
│   ├── test_security_tls_options.py
│   ├── test_task_router_audit.py
│   └── __init__.py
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
    └── week1_server_documentation.md
```

## Team and Contributions

This project was developed collaboratively. Each member maintained their own development branch, and the final integration brings the team modules together.

### 1. Hemali Kachhad — Team Lead / Project Lead

**Focus: DHT, Node Discovery, Task Routing, and CLI Integration**

- Coordinated the team's project work and integration activities.
- Developed the DHT node structure and 160-bit node IDs.
- Implemented XOR-distance calculation.
- Developed the routing table and UDP-based node discovery flow.
- Implemented CPU-load-based task assignment and online/offline node handling.
- Built the Week 4 command-line dashboard.
- Prepared routing and discovery testing notes.

### 2. Stuti — Task Queue and Failover

**Focus: Task Execution, Serialization, Gossip, and Cluster Failover**

- Developed the task queue manager.
- Implemented task serialization and deserialization.
- Added task status tracking and retry handling.
- Developed task rerouting logic.
- Implemented gossip-style peer telemetry.
- Developed the cluster failover orchestrator.
- Added tests for queue processing, retries, serialization, gossip, rerouting, and failover.

### 3. Priyanka — Networking and Security

**Focus: UDP Networking, Heartbeat Monitoring, and TLS Helpers**

- Contributed to the UDP client and server implementation.
- Added message validation and communication tests.
- Developed the UDP heartbeat monitor.
- Implemented TLS client and server context helpers for TCP connections.
- Added TLS documentation and security validation tests.
- Documented the UDP client-server message flow.

### 4. Babu Reddy — Testing and Auditing

**Focus: Mesh Auditing, Execution Tests, and Compatibility Checks**

- Developed the DHT mesh audit utility.
- Prepared task-router execution and assignment audit scenarios.
- Added a UDP test client.
- Prepared serializer transfer and execution testing.
- Developed serializer/reroute compatibility audit tooling.
- Contributed test documentation and integration checks.

## Getting Started

### Requirements

- Python 3.10 or newer
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/hemali1913/MeshWeaver-Team.git
cd MeshWeaver-Team
```

### 2. Create and activate a virtual environment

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

### 3. Install dependencies

Install runtime dependencies:

```bash
pip install -r requirements.txt
```

Install test/development dependencies:

```bash
pip install -r requirements-dev.txt
```

## Running the Project

Run each command from the repository root.

### Start the UDP server

Terminal 1:

```bash
python -m network.network_server
```

### Start the UDP client

Terminal 2:

```bash
python -m network.network_client
```

The client sends a PING message and waits for a PONG response.

### Run node discovery

With the UDP server running:

```bash
python node_discovery.py
```

### Open the CLI dashboard

```bash
python dashboard_cli.py
```

Dashboard options include project overview, team information, module checks, and a CPU-based routing demonstration.

### Run the local cluster and failover demonstration

```bash
python meshweaver_cli.py
```

This command demonstrates local task-queue execution, stale-peer detection, task rerouting, and cluster metrics. It is an in-process simulation, not remote multi-machine task execution.

### Run the DHT mesh audit

```bash
python discovery/mesh_audit.py
```

### Run the task-router audit

```bash
python routing/mesh_execution_test.py
```

### Run the serializer compatibility audit

```bash
python routing/serializer_reroute_compatibility_audit.py
```

## Testing

Run the automated test suite from the repository root:

```bash
python -m pytest -q
```

For verbose output:

```bash
python -m pytest -v
```

The suite includes networking, heartbeat, TLS, task queue, retry, serialization, gossip, rerouting, failover, and task-router audit tests. GitHub Actions automatically runs syntax compilation and the pytest suite on Python 3.11 and 3.12 for pushes and pull requests to `main`. The `FINAL_VALIDATION.md` file contains the project validation checklist and known limitations.

**Important:** Test results should be recorded only after the commands have actually been run in the final integrated environment.

## Implementation Notes and Limitations

- **Dependency:** `task_serializer.py` uses `cloudpickle`; install it through `requirements.txt`.
- **Serialization security:** Never deserialize untrusted task payloads. Pickle-based formats can execute code during deserialization.
- **UDP security:** The TLS helpers protect TCP streams only. They do not encrypt the existing UDP messages; DTLS or another secure UDP protocol would be needed for that.
- **Gossip behaviour:** The current gossip module simulates heartbeat dispatch and local peer telemetry; it is not a full network-wide gossip transport.
- **Failover behaviour:** The current orchestrator demonstrates peer selection and queue hand-off in local process memory. It does not yet transmit and execute tasks on a remote machine.
- **CPU metrics:** CPU loads are recorded by the task router; automatic live CPU sampling is not wired into the router.
- **DHT scope:** The project implements node IDs, XOR distance, routing-table storage, and a bootstrap JOIN flow. It is a DHT-style prototype, not a complete production Kademlia implementation.
- **TLS scope:** Certificate and key files must be supplied by the operator. Do not commit private keys or production certificates.

## Future Improvements

- Implement real authenticated peer-to-peer gossip over the network.
- Add remote task transport and execution between independent worker processes.
- Connect live CPU and memory metrics to task scheduling.
- Add secure UDP transport using DTLS or an equivalent protocol.
- Expand DHT routing and peer discovery toward a complete Kademlia implementation.
- Add CI automation for tests, linting, and type checks.
- Add deployment configuration and operational monitoring.

## License

No license has been selected for this repository yet. Please add a license file before redistributing the project as open-source software.

## Acknowledgements

Built through teamwork, weekly development, testing, and integration by **Hemali Kachhad, Stuti, Priyanka, and Babu Reddy**.

**Project Lead:** Hemali Kachhad

---

*MeshWeaver — learning, building, and connecting distributed systems one node at a time.*
