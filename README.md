# MeshWeaver

**Zero-Dependency Peer-to-Peer (P2P) Async Task Broker**

MeshWeaver is a Python-based project focused on communication and task coordination between multiple nodes in a peer-to-peer network.

## Project Overview

The project is being developed in weekly stages. The early stages focus on networking communication and discovering nodes in a distributed network.

## Technologies and Concepts

- Python
- `asyncio` for asynchronous programming
- UDP networking
- Kademlia-based Distributed Hash Table (DHT) concepts
- Git and GitHub for version control and collaboration

## Hemali Kachhad — Team Lead

### Week 1: Networking Setup

**Main file:** `network_client.py`

Assigned objective: Develop a UDP client using Python's `asyncio` so that a node can send messages or ping other nodes.

Work covered:
- Set up the network client module.
- Worked on asynchronous client-side network communication.
- Implemented message/ping communication with other nodes.
- Tested the client-server PING/PONG communication flow.

### Week 2: DHT Node Discovery

**Main file:** `dht_node.py`

Assigned objective: Implement the basic structure for lightweight DHT node discovery following the Kademlia protocol.

Related Week 2 work:
- Worked on DHT node setup and node identifiers.
- Worked with XOR distance as the basis for comparing node IDs in Kademlia.
- Worked on routing-table and node-discovery components.
- Implemented/ tested JOIN and JOIN_RESPONSE discovery message flow.

## Repository Workflow

- Development work is maintained in individual team-member branches.
- Changes are committed and pushed to GitHub regularly.
- Team integration and complete end-to-end testing are part of the remaining project work.

## Project Status

The Week 1 and Week 2 work has been developed and integrated into the team project. Further integration checks and complete project testing are still in progress.

## Team

- **Hemali Kachhad** — Team Lead
- Stuti
- Priyanka
- Babu Reddy

---

*This README summarizes the project scope and Hemali's Week 1 and Week 2 contribution. It does not claim that the entire MeshWeaver project is complete.*
