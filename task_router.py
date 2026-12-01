
"""
MeshWeaver - Week 3 Day 6
Task Router - Error Handling, Reliability & Task Assignment

Team Member: Hemali Kachhad
"""

import math
from routing_table import RoutingTable


class TaskRouter:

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

            if nodes is None:
                return []

            return nodes

        except Exception as error:
            print("Error retrieving registered nodes:", error)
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
            print("Invalid status. Use True or False.")
            return False

        try:
            node = self.routing_table.get_node(node_id)

            if node is None:
                print("Node not found in routing table.")
                return False

            self.node_status[node_id] = is_online

            if is_online:
                print("Node is now ONLINE:", node_id)
            else:
                print("Node is now OFFLINE:", node_id)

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
            print("Invalid CPU load. Must be a number.")
            return False

        # Reject NaN and infinity
        if not math.isfinite(cpu_load):
            print("Invalid CPU load. Must be a finite number.")
            return False

        if not 0 <= cpu_load <= 100:
            print("CPU load must be between 0 and 100.")
            return False

        try:
            node = self.routing_table.get_node(node_id)

            if node is None:
                print("Node not found in routing table.")
                return False

            if not self.get_node_status(node_id):
                print("Cannot update CPU load. Node is OFFLINE.")
                return False

            self.cpu_loads[node_id] = cpu_load

            print("CPU load updated successfully.")
            return True

        except Exception as error:
            print("Error updating CPU load:", error)
            return False

    def get_cpu_load(self, node_id):

        return self.cpu_loads.get(node_id)

    def display_cpu_loads(self):

        print("\n========== NODE STATUS ==========")

        nodes = self.get_registered_nodes()

        if not nodes:
            print("No nodes registered.")

        else:
            for node in nodes:

                if not isinstance(node, dict):
                    print("Invalid node data detected.")
                    continue

                node_id = node.get("node_id")

                if not node_id:
                    print("Node ID missing.")
                    continue

                cpu_load = self.get_cpu_load(node_id)
                status = self.get_node_status(node_id)

                print("Node ID:", node_id)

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

                print("--------------------------------")

        print("===============================")

    # --------------------------------------------------
    # NODE SELECTION
    # --------------------------------------------------

    def select_lowest_cpu_node(self):

        try:
            nodes = self.get_registered_nodes()
            available_nodes = []

            for node in nodes:

                if not isinstance(node, dict):
                    continue

                node_id = node.get("node_id")

                if not node_id:
                    continue

                cpu_load = self.get_cpu_load(node_id)
                status = self.get_node_status(node_id)

                # Ignore offline or unknown-status nodes
                if status is not True:
                    continue

                # Ignore nodes without CPU information
                if cpu_load is None:
                    continue

                # Ignore invalid CPU values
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
                print("\nNo online nodes available for task routing.")
                return None

            selected_node, lowest_cpu = min(
                available_nodes,
                key=lambda item: item[1]
            )

            print("\n========== NODE SELECTION ==========")
            print("Selected Node:", selected_node["node_id"])
            print("Status: ONLINE")
            print("CPU Load:", str(lowest_cpu) + "%")
            print("==================================")

            return selected_node

        except Exception as error:
            print("Error during node selection:", error)
            return None

    # --------------------------------------------------
    # TASK ASSIGNMENT
    # --------------------------------------------------

    def assign_task(self, task_id):

        try:
            # Validate task ID
            if not isinstance(task_id, str) or not task_id.strip():
                print("Invalid task ID.")
                return False

            task_id = task_id.strip()

            # Prevent duplicate assignments
            if task_id in self.task_assignments:
                print("Task is already assigned:", task_id)
                return False

            # Select the lowest CPU online node
            selected_node = self.select_lowest_cpu_node()

            if selected_node is None:
                print("Task assignment failed:", task_id)
                print("No available online node.")
                return False

            node_id = selected_node.get("node_id")

            if not node_id:
                print("Task assignment failed.")
                print("Selected node has no valid node ID.")
                return False

            # Confirm node is still online
            if self.get_node_status(node_id) is not True:
                print("Task assignment failed.")
                print("Selected node is not online.")
                return False

            # Record task assignment
            self.task_assignments[task_id] = node_id

            print("\n========== TASK ASSIGNMENT ==========")
            print("Task ID:", task_id)
            print("Assigned Node:", node_id)
            print("Assignment Status: SUCCESS")
            print("===================================")

            return True

        except Exception as error:
            print("Unexpected error during task assignment:", error)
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

        else:
            for task_id, node_id in self.task_assignments.items():

                print("Task ID:", task_id)
                print("Assigned Node:", node_id)
                print("-----------------------------------")

        print("====================================")

    # --------------------------------------------------
    # WEEK 3 DAY 6: RELIABILITY CHECK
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
# TESTING
# ------------------------------------------------------

if __name__ == "__main__":

    routing_table = RoutingTable()

    node1 = {
        "node_id": "node001",
        "host": "127.0.0.1",
        "port": 5001
    }

    node2 = {
        "node_id": "node002",
        "host": "127.0.0.1",
        "port": 5002
    }

    node3 = {
        "node_id": "node003",
        "host": "127.0.0.1",
        "port": 5003
    }

    routing_table.add_node(node1)
    routing_table.add_node(node2)
    routing_table.add_node(node3)

    router = TaskRouter(routing_table)

    print("\n===== CPU LOAD TEST =====")

    router.update_cpu_load("node001", 75)
    router.update_cpu_load("node002", 25)
    router.update_cpu_load("node003", 60)

    # Invalid CPU values
    router.update_cpu_load("node001", -10)
    router.update_cpu_load("node001", 110)
    router.update_cpu_load("node001", float("nan"))
    router.update_cpu_load("node001", float("inf"))
    router.update_cpu_load("node001", True)

    print("\n===== NODE STATUS TEST =====")

    router.set_node_status("node003", False)

    # Invalid status
    router.set_node_status("node001", "offline")

    router.display_cpu_loads()

    print("\n===== NODE SELECTION TEST =====")

    router.select_lowest_cpu_node()

    print("\n===== TASK ASSIGNMENT TEST =====")

    router.assign_task("task-001")
    router.assign_task("task-002")

    # Duplicate assignment
    router.assign_task("task-001")

    # Invalid task IDs
    router.assign_task("")
    router.assign_task("   ")
    router.assign_task(123)

    print("\n===== ASSIGNMENT VERIFICATION =====")

    router.verify_task_assignment("task-001")
    router.verify_task_assignment("task-999")

    print("\n===== OFFLINE NODE TEST =====")

    router.set_node_status("node002", False)

    # Only node001 is online now
    router.assign_task("task-003")

    # Turn node001 offline too
    router.set_node_status("node001", False)

    # No online nodes should be available
    router.assign_task("task-004")

    print("\n===== FINAL ASSIGNMENTS =====")

    router.display_task_assignments()

    print("\n===== WEEK 3 DAY 6 TESTING COMPLETED =====")
