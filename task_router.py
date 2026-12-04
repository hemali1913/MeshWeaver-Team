

"""
MeshWeaver - Week 3 Day 7
Task Router - Final Testing, Reliability and Documentation

Team Member: Hemali Kachhad

Features:
1. CPU load management
2. Online/offline node management
3. Lowest CPU node selection
4. Task assignment
5. Duplicate task prevention
6. Offline node handling
7. Task assignment verification
8. Final reliability testing
"""

import math
from routing_table import RoutingTable


class TaskRouter:
    """Manages task distribution across available network nodes."""

    def __init__(self, routing_table=None):
        try:
            self.routing_table = (
                routing_table if routing_table is not None
                else RoutingTable()
            )
        except Exception as error:
            raise RuntimeError(
                "Failed to initialize RoutingTable."
            ) from error

        self.cpu_loads = {}
        self.node_status = {}
        self.task_assignments = {}

        print("Task Router initialized successfully.")

    # --------------------------------------------------
    # NODE MANAGEMENT
    # --------------------------------------------------

    def get_registered_nodes(self):
        try:
            nodes = self.routing_table.get_all_nodes()
            return nodes if isinstance(nodes, list) else []
        except Exception as error:
            print("Error retrieving nodes:", error)
            return []

    def get_node_status(self, node_id):
        try:
            node = self.routing_table.get_node(node_id)

            if node is None:
                return None

            return self.node_status.get(node_id, True)

        except Exception as error:
            print("Error retrieving node status:", error)
            return None

    def set_node_status(self, node_id, is_online):
        if not isinstance(node_id, str) or not node_id.strip():
            print("Invalid node ID.")
            return False

        if not isinstance(is_online, bool):
            print("Invalid node status.")
            return False

        try:
            node_id = node_id.strip()
            node = self.routing_table.get_node(node_id)

            if node is None:
                print("Node not found:", node_id)
                return False

            self.node_status[node_id] = is_online

            print(
                "Node status updated:",
                node_id,
                "ONLINE" if is_online else "OFFLINE"
            )
            return True

        except Exception as error:
            print("Error updating node status:", error)
            return False

    # --------------------------------------------------
    # CPU LOAD MANAGEMENT
    # --------------------------------------------------

    def update_cpu_load(self, node_id, cpu_load):

        if not isinstance(node_id, str) or not node_id.strip():
            print("Invalid node ID.")
            return False

        if isinstance(cpu_load, bool) or not isinstance(
            cpu_load, (int, float)
        ):
            print("Invalid CPU load.")
            return False

        if not math.isfinite(cpu_load):
            print("CPU load must be finite.")
            return False

        if not 0 <= cpu_load <= 100:
            print("CPU load must be between 0 and 100.")
            return False

        try:
            node_id = node_id.strip()

            if self.routing_table.get_node(node_id) is None:
                print("Node not found:", node_id)
                return False

            if self.get_node_status(node_id) is not True:
                print("Cannot update CPU. Node is OFFLINE.")
                return False

            self.cpu_loads[node_id] = cpu_load

            print(
                "CPU load updated:",
                node_id,
                str(cpu_load) + "%"
            )
            return True

        except Exception as error:
            print("CPU update error:", error)
            return False

    def get_cpu_load(self, node_id):
        return self.cpu_loads.get(node_id)

    def display_cpu_loads(self):
        print("\n========== NODE STATUS ==========")

        nodes = self.get_registered_nodes()

        if not nodes:
            print("No nodes registered.")

        for node in nodes:
            if not isinstance(node, dict):
                continue

            node_id = node.get("node_id")

            if not node_id:
                continue

            status = self.get_node_status(node_id)
            cpu_load = self.get_cpu_load(node_id)

            print("\nNode ID:", node_id)

            if status is True:
                print("Status: ONLINE")
            elif status is False:
                print("Status: OFFLINE")
            else:
                print("Status: UNKNOWN")

            if cpu_load is None:
                print("CPU Load: Not available")
            else:
                print("CPU Load:", str(cpu_load) + "%")

        print("\n=================================")

    # --------------------------------------------------
    # LOWEST CPU NODE SELECTION
    # --------------------------------------------------

    def select_lowest_cpu_node(self):

        try:
            available_nodes = []

            for node in self.get_registered_nodes():

                if not isinstance(node, dict):
                    continue

                node_id = node.get("node_id")

                if not node_id:
                    continue

                if self.get_node_status(node_id) is not True:
                    continue

                cpu_load = self.get_cpu_load(node_id)

                if cpu_load is None:
                    continue

                if isinstance(cpu_load, bool):
                    continue

                if not isinstance(cpu_load, (int, float)):
                    continue

                if not math.isfinite(cpu_load):
                    continue

                if not 0 <= cpu_load <= 100:
                    continue

                available_nodes.append((node, cpu_load))

            if not available_nodes:
                print("No online nodes available.")
                return None

            selected_node, lowest_cpu = min(
                available_nodes,
                key=lambda item: item[1]
            )

            print("\n========== NODE SELECTION ==========")
            print("Selected Node:", selected_node["node_id"])
            print("CPU Load:", str(lowest_cpu) + "%")
            print("===================================")

            return selected_node

        except Exception as error:
            print("Node selection error:", error)
            return None

    # --------------------------------------------------
    # TASK ASSIGNMENT
    # --------------------------------------------------

    def assign_task(self, task_id):

        try:
            if not isinstance(task_id, str) or not task_id.strip():
                print("Invalid task ID.")
                return False

            task_id = task_id.strip()

            if task_id in self.task_assignments:
                print("Task already assigned:", task_id)
                return False

            selected_node = self.select_lowest_cpu_node()

            if selected_node is None:
                print("Task assignment failed:", task_id)
                return False

            node_id = selected_node.get("node_id")

            if not node_id:
                print("Selected node has no valid ID.")
                return False

            if self.get_node_status(node_id) is not True:
                print("Selected node is offline.")
                return False

            self.task_assignments[task_id] = node_id

            print("\n========== TASK ASSIGNMENT ==========")
            print("Task ID:", task_id)
            print("Assigned Node:", node_id)
            print("Assignment Status: SUCCESS")
            print("====================================")

            return True

        except Exception as error:
            print("Task assignment error:", error)
            return False

    # --------------------------------------------------
    # TASK INFORMATION
    # --------------------------------------------------

    def get_task_assignment(self, task_id):

        if not isinstance(task_id, str):
            return None

        return self.task_assignments.get(task_id.strip())

    def display_task_assignments(self):

        print("\n========== TASK ASSIGNMENTS ==========")

        if not self.task_assignments:
            print("No tasks assigned.")

        for task_id, node_id in self.task_assignments.items():
            print("Task ID:", task_id)
            print("Assigned Node:", node_id)
            print("------------------------------------")

        print("=====================================")

    # --------------------------------------------------
    # TASK RELIABILITY VERIFICATION
    # --------------------------------------------------

    def verify_task_assignment(self, task_id):

        if not isinstance(task_id, str) or not task_id.strip():
            print("Invalid task ID.")
            return False

        task_id = task_id.strip()

        if task_id not in self.task_assignments:
            print("Task assignment not found:", task_id)
            return False

        node_id = self.task_assignments[task_id]

        if self.get_node_status(node_id) is not True:
            print("WARNING: Assigned node is OFFLINE.")
            print("Task may require reassignment.")
            return False

        print("Task assignment verified successfully.")
        print("Task ID:", task_id)
        print("Assigned Node:", node_id)

        return True


# ------------------------------------------------------
# WEEK 3 DAY 7: FINAL TESTING
# ------------------------------------------------------

def run_day7_tests():

    print("\n")
    print("=" * 55)
    print("MESHWEAVER - WEEK 3 DAY 7 FINAL TESTING")
    print("=" * 55)

    routing_table = RoutingTable()

    nodes = [
        {
            "node_id": "node001",
            "host": "127.0.0.1",
            "port": 5001
        },
        {
            "node_id": "node002",
            "host": "127.0.0.1",
            "port": 5002
        },
        {
            "node_id": "node003",
            "host": "127.0.0.1",
            "port": 5003
        }
    ]

    for node in nodes:
        routing_table.add_node(node)

    router = TaskRouter(routing_table)

    passed = 0
    failed = 0

    def test(name, condition):
        nonlocal passed, failed

        if condition:
            passed += 1
            print("[PASS]", name)
        else:
            failed += 1
            print("[FAIL]", name)

    # TEST 1: CPU LOAD MANAGEMENT

    print("\n--- TEST 1: CPU LOAD MANAGEMENT ---")

    test(
        "Update node001 CPU",
        router.update_cpu_load("node001", 70)
    )

    test(
        "Update node002 CPU",
        router.update_cpu_load("node002", 20)
    )

    test(
        "Update node003 CPU",
        router.update_cpu_load("node003", 45)
    )

    test(
        "Reject invalid CPU load",
        not router.update_cpu_load("node001", 150)
    )

    test(
        "Reject offline CPU update after status change",
        router.set_node_status("node002", False)
        and not router.update_cpu_load("node002", 25)
    )

    # TEST 2: LOWEST CPU NODE SELECTION

    print("\n--- TEST 2: NODE SELECTION ---")

    selected = router.select_lowest_cpu_node()

    test(
        "Select node003 after node002 goes offline",
        selected is not None
        and selected.get("node_id") == "node003"
    )

    # TEST 3: TASK ASSIGNMENT

    print("\n--- TEST 3: TASK ASSIGNMENT ---")

    test(
        "Assign task001 successfully",
        router.assign_task("task001")
    )

    test(
        "Task assigned to node003",
        router.get_task_assignment("task001") == "node003"
    )

    test(
        "Reject duplicate task",
        not router.assign_task("task001")
    )

    test(
        "Reject empty task ID",
        not router.assign_task("")
    )

    test(
        "Reject invalid task ID",
        not router.assign_task(123)
    )

    # TEST 4: ASSIGNMENT VERIFICATION

    print("\n--- TEST 4: RELIABILITY VERIFICATION ---")

    test(
        "Verify active task assignment",
        router.verify_task_assignment("task001")
    )

    test(
        "Reject unknown task",
        not router.verify_task_assignment("unknown-task")
    )

    # TEST 5: OFFLINE NODE HANDLING

    print("\n--- TEST 5: OFFLINE NODE HANDLING ---")

    test(
        "Set node003 offline",
        router.set_node_status("node003", False)
    )

    test(
        "Reject verification of task on offline node",
        not router.verify_task_assignment("task001")
    )

    selected = router.select_lowest_cpu_node()

    test(
        "Select remaining online node001",
        selected is not None
        and selected.get("node_id") == "node001"
    )

    # TEST 6: ALL NODES OFFLINE

    print("\n--- TEST 6: ALL NODES OFFLINE ---")

    test(
        "Set node001 offline",
        router.set_node_status("node001", False)
    )

    selected = router.select_lowest_cpu_node()

    test(
        "Return None when all nodes are offline",
        selected is None
    )

    test(
        "Reject task assignment when all nodes are offline",
        not router.assign_task("task002")
    )

    # TEST 7: FINAL STATUS AND ASSIGNMENTS

    print("\n--- TEST 7: FINAL SYSTEM STATUS ---")

    router.display_cpu_loads()
    router.display_task_assignments()

    # FINAL REPORT

    print("\n")
    print("=" * 55)
    print("WEEK 3 DAY 7 TEST REPORT")
    print("=" * 55)

    print("Total Tests Passed:", passed)
    print("Total Tests Failed:", failed)
    print("Total Tests:", passed + failed)

    if failed == 0:
        print("\nWEEK 3 DAY 7 COMPLETED SUCCESSFULLY!")
        print("All final tests passed.")
    else:
        print("\nSOME TESTS FAILED.")
        print("Please check the errors before committing.")

    print("=" * 55)

    return failed == 0


# ------------------------------------------------------
# MAIN EXECUTION
# ------------------------------------------------------

if __name__ == "__main__":
    run_day7_tests()

