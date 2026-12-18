# Week 4 — Testing and Audit Notes

## Purpose

This report records the Week 4 audit scope and the results previously reported by the contributor in pull request #6. The historical figures below are contributor-reported; they have not been independently reproduced by this cleanup change.

## Reported environment

- Operating system: Windows 11
- Python: 3.12
- Test framework: pytest

## Reported test results

The Week 4 contributor reported:

- 96 pytest tests passed and 9 subtests passed.
- 6/6 targeted cluster failover and shutdown tests passed.
- DHT mesh audit completed.
- UDP PING/PONG communication passed.
- Server-offline handling and communication after server restart were tested.
- The contributor reported all 5 checks in the original `final_audit.py` as passed.

These results should be treated as historical contributor-reported results until reproduced against the current branch.

## Audit correction

The original audit script invoked `network.network_test_client` without starting `network.network_server`. That made the UDP check dependent on a server already running in another terminal. The replacement `final_audit.py` on this cleanup branch starts a local UDP server, runs the repository's existing `network.network_extended_audit`, and stops the server afterward.

The original script also checked for a `failover_count` field in the CLI output. The current CLI returns this value inside the `cluster_metrics` object. The replacement script parses the JSON and checks the actual metrics structure.

## Known project limitations

- The failover CLI uses in-process peer queues; it is a simulation, not proof of multi-machine failover.
- The DHT audit checks logical node objects and XOR-distance properties; it does not prove automatic peer discovery across independent machines.
- UDP control messages are not encrypted by the repository's TLS-over-TCP helpers.
- CPU-aware routing uses recorded CPU-load values; do not describe it as continuous live CPU monitoring.
- The project uses `cloudpickle`, so it is not zero-dependency.

## Reproduction

From the repository root, install development dependencies and run:

```bash
python -m pip install -r requirements-dev.txt
python final_audit.py
```

Review the command output and the latest GitHub Actions run before publishing new test counts or claiming all checks pass.
