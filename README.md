# MeshWeaver-Team
Team project for Python Development Internship
# MeshWeaver – Zero-Dependency P2P Async Task Broker

## Project Overview

MeshWeaver is a Peer-to-Peer (P2P) asynchronous task broker developed using Python.

The project allows multiple nodes to communicate, discover available peers, share tasks, select suitable nodes for task execution, and handle node failures.

The initial prototype runs multiple Python processes on the same computer using different network ports.

## Team

- Hemali – Project Lead
- Priyanka – Networking / Routing
- Stuti – Serialization / Discovery
- Babu Reddy – Testing & Auditing

## My Role – Testing & Auditing

My responsibility is to test and audit the components developed by the team.

I work on:

- Networking tests
- Serialization tests
- DHT node and mesh audits
- Task execution test scenarios
- Task assignment testing
- Heartbeat and failure-handling test scenarios
- Integration testing
- Recording test results and limitations

## Week 1 – Networking & Serialization

### Networking

The project uses UDP for small control messages such as:

- PING
- PONG
- HELLO
- Node status messages

I tested the PING → PONG communication between the client and server.

### Serialization

Serialization converts a Python task/function into bytes so that it can be transferred.

Deserialization converts the received bytes back into a callable task.

### Week 1 Testing Completed

- Serialization round-trip testing
- Localhost socket task transfer
- Deserialization testing
- Restored task execution
- UDP PING → PONG testing

### Week 1 Result

All tested Week 1 components passed successfully.

## Week 2 – DHT & Mesh Audit

Week 2 focused on the Distributed Hash Table (DHT) node structure and mesh auditing.

The audit created 10 local DHT nodes using different ports.

### Tests Performed

- Created 10 DHT nodes
- Verified unique node IDs
- Verified unique node ports
- Checked node information
- Checked routing table structure
- Tested XOR distance calculation
- Verified XOR distance symmetry
- Verified self-distance is zero

### Week 2 Result

The DHT node structure and XOR-distance calculations were successfully verified.

### Current Limitation

Automatic peer discovery was not yet implemented in the version tested during Week 2.

Therefore, the audit records automatic peer discovery as pending rather than claiming it as completed.

## Week 3 – Task Execution & Routing Audit

Week 3 focuses on testing and auditing task execution and task assignment.

Current test scenarios include:

- Basic task execution
- Task result verification
- Node failure handling
- Task rerouting
- Heartbeat failure detection
- CPU-based task assignment
- Task assignment verification

The testing code is prepared for integration with the team's TaskRouter, heartbeat, and rerouting implementations.

## Technologies

- Python
- UDP
- Asyncio
- JSON
- Cloudpickle
- Git & GitHub

## Repository Structure

```text
MeshWeaver-Team/
│
├── network/
│   ├── network_server.py
│   └── network_test_client.py
│
├── serialization/
│
├── discovery/
│   └── mesh_audit.py
│
├── routing/
│   └── mesh_execution_test.py
│
└── README.md
```

## Testing Approach

The testing work follows this process:

1. Understand the component requirements.
2. Prepare test scenarios.
3. Run the available implementation.
4. Verify expected behavior.
5. Record PASS, FAIL, or PENDING status.
6. Report limitations honestly.
7. Perform integration testing when the implementation becomes available.

## Project Status

- Week 1 – Networking & Serialization Testing: Completed
- Week 2 – DHT & Mesh Audit: Completed
- Week 3 – Task Execution & Routing Audit: In Progress
- Week 4 – Simulation & Final Audit: Upcoming

## Note

This repository contains the team's ongoing development work. Some components are integrated progressively as individual team members complete their implementations.
