
"""
MeshWeaver - Week 4
P2P Async Task Broker (cloudpickle serializer dependency)
CLI Dashboard

Team:
- Hemali Kachhad: Project Lead and Task Routing
- Priyanka: Networking, Heartbeat and Security
- Stuti: Task Queue, Serialization and Failover
- Babu Reddy: Testing and Auditing
"""

from pathlib import Path
import importlib.util


PROJECT_NAME = "MESHWEAVER"
PROJECT_DESCRIPTION = "Zero-Dependency P2P Async Task Broker"

BASE_DIR = Path(__file__).resolve().parent

TEAM = [
    ("Hemali Kachhad", "Project Lead, DHT and Task Routing"),
    ("Priyanka", "Networking, Heartbeat and Security"),
    ("Stuti", "Task Queue, Serialization and Failover"),
    ("Babu Reddy", "Testing and Mesh Auditing"),
]

MODULES = [
    ("DHT Node", "dht_node.py"),
    ("Node Discovery", "node_discovery.py"),
    ("Routing Table", "routing_table.py"),
    ("Task Router", "task_router.py"),
    ("Task Queue", "task_queue.py"),
    ("Task Serializer", "task_serializer.py"),
    ("Gossip Protocol", "gossip_protocol.py"),
    ("Cluster Failover", "cluster_failover.py"),
    ("Network Client", "network/network_client.py"),
    ("Network Server", "network/network_server.py"),
    ("Heartbeat Monitor", "routing/heartbeat_monitor.py"),
    ("TLS Security", "security/security_tls.py"),
    ("Mesh Audit", "discovery/mesh_audit.py"),
    ("Mesh Execution Test", "routing/mesh_execution_test.py"),
]



def line():
    print("=" *  sixty())


def sixty():
    return 60


def show_header():
    print("\n" + "=" * 60)
    print("             MESHWEAVER CLI DASHBOARD")
    print("=" * 60)
    print(" Project :", PROJECT_NAME)
    print(" Type    :", PROJECT_DESCRIPTION)
    print(" Version :", "Week 4 Integration")
    print("=" * 60)



def show_overview():
    print("\n--------------- PROJECT OVERVIEW ---------------")
    print("Project Name :", PROJECT_NAME)
    print("Architecture :", "Peer-to-Peer (P2P)")
    print("Programming  :", "Python")
    print("Networking   :", "UDP / Asyncio modules")
    print("Routing      :", "DHT and CPU-based task routing")
    print("Reliability  :", "Task retry and cluster failover")
    print("Dashboard    :", "Python Standard Library")
    print("Serializer   :", "cloudpickle dependency")
    print("------------------------------------------------")



def show_team():
    print("\n---------------- TEAM MEMBERS ----------------")

    for number, (name, role) in enumerate(TEAM, start=1):
        print(f"{number}. {name}")
        print(f"   Responsibility: {role}")

    print("-----------------------------------------------")



def check_project_modules():
    print("\n--------------- MODULE STATUS ----------------")

    available = 0
    missing = 0

    for module_name, relative_path in MODULES:
        full_path = BASE_DIR / relative_path

        if full_path.is_file():
            print(f"[AVAILABLE] {module_name}")
            available += 1
        else:
            print(f"[MISSING]   {module_name}")
            missing += 1

    print("-----------------------------------------------")
    print("Available modules:", available)
    print("Missing modules  :", missing)
    print("Total checked    :", len(MODULES))

    if missing == 0:
        print("All listed project files are present.")
    else:
        print("Some modules still need integration.")

    # Check the optional serializer dependency without importing it.
    if importlib.util.find_spec("cloudpickle") is not None:
        print("Serializer dependency: cloudpickle is installed.")
    else:
        print("Serializer dependency: cloudpickle is NOT installed.")
        print("Task serialization may not work until dependency is addressed.")

    print("-----------------------------------------------")



def run_routing_demo():
    print("\n----------- CPU-BASED ROUTING DEMO -----------")

    try:
        from routing_table import RoutingTable
        from task_router import TaskRouter

        # Create an in-memory routing table.
        routing_table = RoutingTable()

        # Register demonstration nodes.
        demo_nodes = [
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

        for node in demo_nodes:
            routing_table.add_node(node)

        # Initialize the actual project TaskRouter.
        router = TaskRouter(routing_table)

        # Demonstration CPU loads.
        router.update_cpu_load("node001", 70)
        router.update_cpu_load("node002", 25)
        router.update_cpu_load("node003", 45)

        # Display node status.
        router.display_cpu_loads()

        # Assign a demonstration task.
        task_id = "dashboard-demo-task"

        print("\nAssigning demonstration task...")
        success = router.assign_task(task_id)

        if success:
            assigned_node = router.get_task_assignment(task_id)
            print("\nTask Assignment Successful!")
            print("Task ID      :", task_id)
            print("Assigned Node:", assigned_node)

            verified = router.verify_task_assignment(task_id)
            print("Verification :", "PASSED" if verified else "FAILED")
        else:
            print("Task assignment could not be completed.")

        print("\nRouting demonstration completed.")

    except ImportError as error:
        print("\nRouting modules are not available yet.")
        print("Please integrate routing_table.py and task_router.py.")
        print("Details:", error)

    except Exception as error:
        print("\nAn error occurred during the routing demo:")
        print(error)

    print("-----------------------------------------------")



def show_menu():
    while True:
        show_header()

        print("\n              MAIN MENU")
        print("1. Project Overview")
        print("2. Team Information")
        print("3. Check Project Modules")
        print("4. Run CPU-Based Task Routing Demo")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            show_overview()

        elif choice == "2":
            show_team()

        elif choice == "3":
            check_project_modules()

        elif choice == "4":
            run_routing_demo()

        elif choice == "5":
            print("\nThank you for using MeshWeaver Dashboard!")
            print("Exiting application...")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")

        if choice in ("1", "2", "3", "4"):
            input("\nPress Enter to return to the main menu...")



if __name__ == "__main__":
    try:
        show_menu()
    except KeyboardInterrupt:
        print("\n\nDashboard stopped by user.")
