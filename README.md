# MeshWeaver — Hemali Kachhad's Week 1–4 Development Record

**Role:** Team Lead  
**Contributor:** Hemali Kachhad  
**Project:** MeshWeaver — Peer-to-Peer (P2P) Asynchronous Task Broker  
**Primary areas:** UDP Networking, DHT Node Discovery, CPU-Aware Task Routing, Testing, and CLI Dashboard

---

## About the Project

MeshWeaver is an educational Python prototype that explores how nodes in a peer-to-peer network can communicate, discover one another, maintain node information, and distribute tasks across available nodes.

The work was completed in weekly stages. My contribution grew from building the UDP client in Week 1 to implementing node discovery and routing foundations, developing CPU-aware task assignment in Week 3, and creating a command-line project dashboard in Week 4.

> **Project scope note:** “Zero-Dependency P2P Async Task Broker” is the project title used during development. The repository may use optional or third-party packages for particular features (for example, task serialization). Therefore, the project should not be described as having no dependencies in every configuration. This is a learning prototype, not a production-ready distributed task broker.

## My Work at a Glance

| Week | Focus | Main files / deliverables |
|---|---|---|
| Week 1 | UDP networking setup and client-server communication | `network/network_client.py`, networking tests and reports |
| Week 2 | DHT node foundation, XOR distance, routing table and node discovery | `dht_node.py`, `routing_table.py`, `node_discovery.py` |
| Week 3 | CPU-aware task routing, node availability and reliability checks | `task_router.py`, Week 3 Day 7 testing |
| Week 4 | Project CLI dashboard and integration overview | `dashboard_cli.py` |

---

# Weekly Development Details

## Week 1 — UDP Networking Setup

**Objective:** Build the client-side foundation for communication between MeshWeaver nodes using UDP and Python's `asyncio`.

**Main file:** `network/network_client.py`

### Work completed
- Created the asynchronous `UDPClient` using `asyncio.DatagramProtocol`.
- Set up a UDP client endpoint and message transport.
- Implemented JSON message encoding and sending to a server address.
- Added response handling through `datagram_received()`.
- Implemented a PING request and handling for a PONG response.
- Added a response future and timeout handling using `asyncio.wait_for()`.
- Added handling for invalid JSON, invalid UTF-8 responses, socket errors and connection loss.
- Closed the UDP transport safely after the communication attempt.

### Testing and verification
The Week 1 testing reports document these checks:
- Python syntax check.
- UDP server startup.
- PING/PONG communication.
- Timeout behaviour when the server is unavailable.
- Invalid JSON message handling.
- Unsupported message type handling.

The Day 6 report also records successful checks for PING/PONG, timeout and unsupported-message handling. The Day 7 report records all six listed networking checks as PASS.

**Outcome:** A reusable asynchronous UDP client was developed, with basic response processing and error/timeout handling.

## Week 2 — DHT Node and Node Discovery

**Objective:** Build the basic node identity and discovery foundation using concepts from the Kademlia Distributed Hash Table (DHT).

**Main files:** `dht_node.py`, `routing_table.py`, `node_discovery.py`

### Work completed

**1. DHT node foundation — `dht_node.py`**
- Created the `DHTNode` class.
- Generated a unique 160-bit node identifier using a 20-byte hexadecimal ID.
- Stored each node's host and port information.
- Added a method to return the node's information as a dictionary.
- Implemented XOR distance calculation between node identifiers.
- Connected the DHT node with its routing table.

**2. Routing table — `routing_table.py`**
- Created a structure to store discovered nodes using their node IDs.
- Implemented adding and removing nodes.
- Prevented duplicate node entries.
- Added methods to retrieve one node or all registered nodes.
- Added a display method to inspect the routing table.

**3. Node discovery — `node_discovery.py`**
- Implemented UDP-based communication with a bootstrap node.
- Created a JOIN request containing the joining node's information.
- Processed the JOIN_RESPONSE message.
- Checked the response type, status and required node fields.
- Validated the received node ID, host and port.
- Added a successfully discovered node to the routing table.
- Handled timeout, socket and JSON-decoding errors.

### Key concepts used
- Distributed Hash Table (DHT)
- Kademlia-style 160-bit node IDs
- XOR distance
- Bootstrap node
- JOIN / JOIN_RESPONSE message flow
- Routing table management

**Outcome:** The project gained a basic DHT node model, node-information storage and a bootstrap-based discovery flow. This is a foundational implementation of DHT concepts, not a complete Kademlia implementation.

## Week 3 — CPU-Aware Task Routing and Reliability

**Objective:** Develop task-routing logic that selects an available node using its recorded CPU load and handles basic node/task reliability cases.

**Main file:** `task_router.py`

### Work completed
- Created the `TaskRouter` class and connected it with the routing table.
- Added node availability management with ONLINE and OFFLINE status.
- Implemented CPU-load updates and retrieval for registered nodes.
- Added validation so CPU load must be a finite numeric value between 0 and 100.
- Prevented CPU-load updates for offline or unknown nodes.
- Implemented selection of the online node with the lowest recorded CPU load.
- Added task assignment to the selected node.
- Prevented duplicate task IDs and rejected invalid or empty task IDs.
- Added methods to retrieve and display task assignments.
- Implemented task-assignment verification.
- Added checks for offline assigned nodes and cases where no online nodes are available.
- Added a Week 3 Day 7 self-test routine in `task_router.py` to exercise CPU management, node selection, task assignment, duplicate prevention and offline-node handling.

### Example routing scenario
The built-in demonstration registers three sample nodes and records CPU loads. The router then chooses the eligible online node with the lowest recorded CPU load and assigns a demonstration task to it.

**Important:** The CPU values used by this routing module are values recorded in the router for the demonstration. They should not be presented as continuous, live operating-system CPU monitoring.

**Outcome:** A basic CPU-aware task-selection and assignment module was implemented, including validation and offline-node checks.

## Week 4 — CLI Dashboard and Project Integration

**Objective:** Create a simple command-line dashboard so the project structure, team responsibilities and routing demonstration can be reviewed from one menu.

**Main file:** `dashboard_cli.py`

### Work completed
- Created the MeshWeaver CLI dashboard with a clear project header.
- Added a Project Overview menu option describing the P2P architecture and major concepts.
- Added a Team Information option showing team members and their responsibilities.
- Added a Project Module Status option that checks whether the listed project files are present.
- Added a check for the optional `cloudpickle` package without importing it.
- Integrated a CPU-based routing demonstration using `RoutingTable` and `TaskRouter`.
- Added sample node registration and demonstration CPU-load values.
- Displayed node status and CPU values during the demo.
- Demonstrated task assignment and assignment verification.
- Added input validation for menu choices and a clean exit option.
- Used Python standard-library features such as `pathlib` and `importlib.util` for file and dependency checks.

### Dashboard menu
1. Project Overview
2. Team Information
3. Check Project Modules
4. Run CPU-Based Task Routing Demo
5. Exit

**Outcome:** A menu-driven dashboard was created to help reviewers understand the project, inspect module availability and run the CPU-based routing demonstration.

---

## Technical Skills and Concepts Applied

- Python programming and object-oriented design
- Asynchronous programming with `asyncio`
- UDP socket communication
- JSON message encoding and decoding
- Error handling and timeout management
- DHT and Kademlia concepts
- 160-bit node identifiers and XOR distance
- Routing-table data management
- CPU-aware task selection
- ONLINE / OFFLINE node-state handling
- Input validation and reliability checks
- Command-line interface development
- Git and GitHub branch-based collaboration
- Testing, debugging and technical documentation

## Key Files for Reviewing My Contribution

| File | Purpose |
|---|---|
| `network/network_client.py` | Asynchronous UDP client, PING request, response handling and timeout |
| `dht_node.py` | DHT node identity, node details and XOR distance |
| `routing_table.py` | Add, remove, retrieve and display known nodes |
| `node_discovery.py` | Bootstrap-based JOIN and JOIN_RESPONSE discovery |
| `task_router.py` | CPU-load management, node selection, task assignment and verification |
| `dashboard_cli.py` | Week 4 menu-driven dashboard and routing demo |
| `DAY6_TESTING.md` | Week 1 Day 6 networking test report |
| `DAY7_TESTING.md` | Week 1 Day 7 networking test report |
| `FINAL_VALIDATION.md` | Project validation areas and checklist |

## How to Explore the Main Demonstrations

Run these commands from the repository's root directory.

**1. Open the CLI dashboard**
```bash
python dashboard_cli.py
```

Choose option **4** to run the CPU-based task-routing demonstration.

**2. Run the DHT node example**
```bash
python dht_node.py
```

This creates sample nodes, adds a node to a routing table and displays their XOR distance.

**3. Run node discovery**
```bash
python node_discovery.py
```

The discovery example expects a bootstrap node to be available at the configured host and port. Start the compatible bootstrap/server process before running this example.

**4. Run the UDP client**
```bash
python -m network.network_client
```

The client expects a UDP server at the configured address (`127.0.0.1:5000`). Start the server in another terminal:
```bash
python -m network.network_server
```

## My Role as Team Lead

Along with my individual development tasks, I worked as the team lead and helped coordinate the project across its weekly stages. My responsibilities included:
- Tracking weekly development progress and deliverables.
- Working on the DHT and task-routing areas.
- Reviewing how the modules fit together.
- Testing available work and helping with integration into the main project.
- Preparing the Week 4 dashboard to make the project easier to review.
- Maintaining project documentation and communicating the overall project status.

The dashboard's team section records the planned areas of responsibility:
- **Hemali Kachhad:** Project lead, DHT and task routing.
- **Priyanka:** Networking, heartbeat and security.
- **Stuti:** Task queue, serialization and failover.
- **Babu Reddy:** Testing and mesh auditing.

This README focuses on my Week 1–4 work; it does not claim that every team module was individually developed by me.

## Current Scope and Limitations

MeshWeaver is an academic/learning prototype. The following points are important when demonstrating it:
- The DHT and discovery code demonstrates foundational concepts; it is not a complete production Kademlia network.
- The task router selects nodes using CPU-load values recorded in its in-memory state; it is not a live cluster-wide resource monitor.
- The dashboard's module check reports whether expected files exist; it does not prove that every module is operational.
- Some project features may require optional dependencies, such as `cloudpickle`.
- Pickle-based deserialization of untrusted data is unsafe and must not be used with untrusted sources.
- A successful local demonstration does not by itself establish production readiness, security or full distributed execution.

## Final Summary

Across Weeks 1–4, my work progressed through four connected stages:

1. **Week 1:** Built and tested the asynchronous UDP client communication flow.
2. **Week 2:** Developed DHT node identity, XOR distance, routing-table operations and bootstrap-based node discovery.
3. **Week 3:** Implemented CPU-aware node selection, task assignment and basic reliability checks.
4. **Week 4:** Created the CLI dashboard with project overview, team details, module checks and a CPU-routing demonstration.

These contributions helped establish the networking, discovery, routing and review-dashboard foundations of MeshWeaver.

---

**Developed as part of the MeshWeaver Team Project**  
**Team Lead: Hemali Kachhad**  
**Branch: `Member_-Hemali-Kachhad`**
