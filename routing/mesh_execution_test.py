"""
Week 3 - Mesh Execution Audit

Purpose:
    Test and audit the actual MeshWeaver TaskRouter implementation.

This file contains testing code only.
It does not implement TaskRouter or RoutingTable.
"""

import os
import sys

# Add the project root to Python's import path so that the
# existing TaskRouter and RoutingTable can be imported.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


def create_test_router():
    """Create a TaskRouter with test nodes."""
    from task_router import TaskRouter
    from routing_table import RoutingTable

    routing_table = RoutingTable()

    routing_table.add_node({
        "node_id": "test-node-1",
        "host": "127.0.0.1",
        "port": 5001
    })

    routing_table.add_node({
        "node_id": "test-node-2",
        "host": "127.0.0.1",
        "port": 5002
    })

    routing_table.add_node({
        "node_id": "test-node-3",
        "host": "127.0.0.1",
        "port": 5003
    })

    router = TaskRouter(routing_table)

    return router


def audit_cpu_based_assignment():
    """
    Verify that the TaskRouter selects the online node
    with the lowest CPU load.
    """
    print("\nTEST 6: CPU-based task assignment")

    try:
        router = create_test_router()

        router.update_cpu_load("test-node-1", 70)
        router.update_cpu_load("test-node-2", 25)
        router.update_cpu_load("test-node-3", 50)

        selected_node = router.select_lowest_cpu_node()

        if selected_node is not None:
            selected_id = selected_node.get("node_id")

            print("Selected node:", selected_id)
            print("Expected node: test-node-2")

            if selected_id == "test-node-2":
                print("PASS: Lowest CPU online node selected")
                return True

            print("FAIL: Incorrect node selected")
            return False

        print("FAIL: No node was selected")
        return False

    except Exception as error:
        print("FAIL: CPU assignment test error:", error)
        return False


def audit_task_assignment():
    """
    Verify that a task is assigned to the selected
    lowest-CPU online node.
    """
    print("\nTEST 7: Task assignment")

    try:
        router = create_test_router()

        router.update_cpu_load("test-node-1", 70)
        router.update_cpu_load("test-node-2", 25)
        router.update_cpu_load("test-node-3", 50)

        result = router.assign_task("TASK-001")

        assigned_node = router.get_task_assignment("TASK-001")

        print("Assignment result:", result)
        print("Assigned node:", assigned_node)

        if result is True and assigned_node == "test-node-2":
            print("PASS: Task assigned to lowest-CPU online node")
            return True

        print("FAIL: Task assignment did not match expected node")
        return False

    except Exception as error:
        print("FAIL: Task assignment test error:", error)
        return False


def audit_task_assignment_verification():
    """
    Verify that an assigned task can be checked using
    its task ID.
    """
    print("\nTEST 8: Task assignment verification")

    try:
        router = create_test_router()

        router.update_cpu_load("test-node-1", 70)
        router.update_cpu_load("test-node-2", 25)
        router.update_cpu_load("test-node-3", 50)

        router.assign_task("TASK-002")

        assignment = router.get_task_assignment("TASK-002")
        verification = router.verify_task_assignment("TASK-002")

        print("Recorded assignment:", assignment)
        print("Verification result:", verification)

        if assignment == "test-node-2" and verification is True:
            print("PASS: Task assignment verified successfully")
            return True

        print("FAIL: Task assignment verification failed")
        return False

    except Exception as error:
        print("FAIL: Task verification test error:", error)
        return False


def audit_duplicate_task_assignment():
    """
    Verify that the same task cannot be assigned twice.
    """
    print("\nTEST 9: Duplicate task assignment")

    try:
        router = create_test_router()

        router.update_cpu_load("test-node-1", 70)
        router.update_cpu_load("test-node-2", 25)
        router.update_cpu_load("test-node-3", 50)

        first_result = router.assign_task("TASK-003")
        second_result = router.assign_task("TASK-003")

        print("First assignment:", first_result)
        print("Second assignment:", second_result)

        if first_result is True and second_result is False:
            print("PASS: Duplicate task assignment prevented")
            return True

        print("FAIL: Duplicate task assignment was not prevented")
        return False

    except Exception as error:
        print("FAIL: Duplicate assignment test error:", error)
        return False


def audit_offline_node_handling():
    """
    Verify that an offline node is not selected
    for task assignment.
    """
    print("\nTEST 10: Offline node handling")

    try:
        router = create_test_router()

        router.update_cpu_load("test-node-1", 70)
        router.update_cpu_load("test-node-2", 25)
        router.update_cpu_load("test-node-3", 50)

        router.set_node_status("test-node-2", False)

        selected_node = router.select_lowest_cpu_node()

        if selected_node is not None:
            selected_id = selected_node.get("node_id")
            print("Selected node after test-node-2 became offline:", selected_id)

            if selected_id == "test-node-3":
                print("PASS: Offline node was excluded from selection")
                return True

            print("FAIL: Offline node handling is incorrect")
            return False

        print("FAIL: No online node was selected")
        return False

    except Exception as error:
        print("FAIL: Offline node test error:", error)
        return False


def run_audit():
    """Run all available TaskRouter integration tests."""

    print("\n========== WEEK 3 TASKROUTER AUDIT ==========")

    results = []

    results.append(audit_cpu_based_assignment())
    results.append(audit_task_assignment())
    results.append(audit_task_assignment_verification())
    results.append(audit_duplicate_task_assignment())
    results.append(audit_offline_node_handling())

    passed = results.count(True)
    total = len(results)

    print("\n========== AUDIT SUMMARY ==========")
    print(f"Tests passed: {passed}/{total}")

    if passed == total:
        print("ALL TASKROUTER AUDIT TESTS PASSED")
    else:
        print("Some TaskRouter audit tests require investigation.")


if __name__ == "__main__":
    run_audit()