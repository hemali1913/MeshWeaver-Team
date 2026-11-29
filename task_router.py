"""
MeshWeaver - Week 3 Day 4
Task Router - Offline Node Handling
Team Member: Hemali Kachhad
"""

from routing_table import RoutingTable


class TaskRouter:

    def __init__(self, routing_table=None):
        if routing_table is None:
            self.routing_table = RoutingTable()
        else:
            self.routing_table = routing_table

        self.cpu_loads = {}
        self.node_status = {}

        print("Task Router initialized successfully.")

    def get_registered_nodes(self):
        return self.routing_table.get_all_nodes()

    def get_node_status(self, node_id):
        node = self.routing_table.get_node(node_id)

        if node is None:
            return None

        return self.node_status.get(node_id, True)

    def set_node_status(self, node_id, is_online):

        if not isinstance(is_online, bool):
            print("Invalid status. Use True or False.")
            return False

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

    def update_cpu_load(self, node_id, cpu_load):

        if isinstance(cpu_load, bool) or not isinstance(
            cpu_load, (int, float)
        ):
            print("Invalid CPU load. Must be a number.")
            return False

        if not 0 <= cpu_load <= 100:
            print("CPU load must be between 0 and 100.")
            return False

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

    def get_cpu_load(self, node_id):
        return self.cpu_loads.get(node_id)

    def display_cpu_loads(self):

        print("\n========== NODE STATUS ==========")

        nodes = self.get_registered_nodes()

        if not nodes:
            print("No nodes registered.")
        else:
            for node in nodes:

                node_id = node["node_id"]
                cpu_load = self.get_cpu_load(node_id)
                status = self.get_node_status(node_id)

                print("Node ID:", node_id)

                if status:
                    print("Status: ONLINE")
                else:
                    print("Status: OFFLINE")

                if cpu_load is None:
                    print("CPU Load: Not available")
                else:
                    print("CPU Load:", str(cpu_load) + "%")

                print("--------------------------------")

        print("===============================")

    def select_lowest_cpu_node(self):

        nodes = self.get_registered_nodes()
        available_nodes = []

        for node in nodes:

            node_id = node["node_id"]
            cpu_load = self.get_cpu_load(node_id)
            status = self.get_node_status(node_id)

            # Ignore offline nodes
            if not status:
                continue

            # Ignore nodes without CPU information
            if cpu_load is None:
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

    router.update_cpu_load("node001", 75)
    router.update_cpu_load("node002", 25)
    router.update_cpu_load("node003", 60)

    # Mark node003 as offline
    router.set_node_status("node003", False)

    # Display node status and CPU loads
    router.display_cpu_loads()

    # Select the lowest CPU load among online nodes
    router.select_lowest_cpu_node()