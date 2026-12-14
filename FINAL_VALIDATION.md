# MeshWeaver — Final Project Validation Guide

This document is the repeatable checklist for validating the integrated repository. A checkbox should be marked only after the corresponding command or scenario has been executed against the current checkout.

## Project scope

MeshWeaver is an educational Python prototype combining UDP communication, DHT-style node identifiers and XOR distance, node discovery, routing tables, CPU-aware task selection, task queues, serialization, heartbeat/gossip-style telemetry, local failover demonstrations, TLS helpers for TCP, and CLI/audit tools.

It is not a production-ready distributed broker. See the README for architecture, setup, run instructions, team contributions, and known limitations.

## Environment

- Python 3.11 or 3.12 (versions used by the configured GitHub Actions matrix)
- Install runtime dependencies: `python -m pip install -r requirements.txt`
- Install test dependencies: `python -m pip install -r requirements-dev.txt`

## Validation checklist

### 1. Static compilation

```bash
python -m compileall -q .
``

- [ ] Python compilation completes without errors.

### 2. Automated tests

```bash
python -m pytest -q
``

- [ ] Full pytest suite completes successfully.
- [ ] Any failure is investigated and documented; do not report a pass when tests were skipped or blocked.

### 3. UDP communication

Terminal 1:

```bash
python -m network.network_server
``

Terminal 2:

```bash
python -m network.network_client
python -m network.network_extended_audit
``

- [ ] PING receives PONG.
- [ ] Unsupported message types receive an ERROR response.
- [ ] Invalid JSON receives an ERROR response.
- [ ] Invalid UTF-8 receives an ERROR response.

### 4. Node discovery and DHT-style checks

```bash
python node_discovery.py
python -m discovery.mesh_audit
``

- [ ] JOIN/discovery response is checked with the UDP server running.
- [ ] Node IDs are unique in the audit run.
- [ ] XOR distance is symmetric.
- [ ] A node's distance to itself is zero.

### 5. Routing and task processing

```bash
python routing/mesh_execution_test.py
python -m pytest -q
``

- [ ] CPU-load validation and eligible-node selection are checked.
- [ ] Duplicate task assignment behaviour is checked.
- [ ] Queue execution and task status tracking are checked.
- [ ] Retry behaviour is checked.

### 6. Serialization

```bash
python serializer_test.py
python routing/serializer_reroute_compatibility_audit.py
``

- [ ] Serialization and deserialization work with trusted test payloads.
- [ ] Callable arguments and keyword arguments are checked.
- [ ] Untrusted serialized payloads are never loaded.

### 7. Monitoring and failover demonstration

```bash
python meshweaver_cli.py
``

- [ ] Heartbeat and peer-status tests pass.
- [ ] The local stale-peer/failover demonstration completes.
- [ ] Output is described accurately as an in-process simulation, not remote machine failover.

### 8. Dashboard

```bash
python dashboard_cli.py
``

- [ ] Project overview opens.
- [ ] Team information opens.
- [ ] Module availability check runs.
- [ ] CPU-based routing demonstration runs.

### 9. TLS helper tests

```bash
python -m pytest -q tests/test_security_tls.py tests/test_security_tls_certificates.py tests/test_security_tls_options.py tests/test_security_tls_validation.py
``

- [ ] TLS helper tests pass with the test fixtures provided by the repository.
- [ ] TLS is described as TCP protection; existing UDP messages are not encrypted by these helpers.

## Continuous integration

GitHub Actions runs the workflow in `.github/workflows/ci.yml` for pushes and pull requests to `main`. It installs dependencies, compiles Python files, and runs pytest on Python 3.11 and 3.12.

Always check the latest run here: [MeshWeaver GitHub Actions](https://github.com/hemali1913/MeshWeaver-Team/actions).

## Known limitations

- The project is an educational prototype, not a production-ready distributed broker.
- `cloudpickle` is a runtime dependency; the project is not zero-dependency.
- Pickle-based deserialization must only be used with trusted data.
- Gossip telemetry and failover include local/simulated behaviour.
- CPU-based routing uses recorded values; live CPU sampling is not fully integrated.
- TLS helpers protect TCP connections, not the current UDP transport.
- Multi-machine peer discovery and remote task execution have not been established by the local demonstrations.

## Historical weekly audit notes

Historical contributor-reported results are preserved in [docs/weekly_audit_reports.md](docs/weekly_audit_reports.md). They are not a substitute for running the current checklist and reviewing the latest CI run.

---

**Project Lead:** Hemali Kachhad  
**Repository:** [hemali1913/MeshWeaver-Team](https://github.com/hemali1913/MeshWeaver-Team)
