import sys
from pathlib import Path

# Add the main project folder to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import task_serializer


def sample_task(a, b):
    return a + b


def run_audit():
    print("\nMESHWEAVER SERIALIZER COMPATIBILITY AUDIT")
    print("=" * 45)

    required_items = [
        "serialize_task",
        "deserialize_task",
        "TaskSerializationError"
    ]

    for item in required_items:
        if hasattr(task_serializer, item):
            print(f"PASS: {item} is available")
        else:
            print(f"ISSUE: {item} is missing")

    print("\nTesting serialization and execution...")

    try:
        payload = task_serializer.serialize_task(
            sample_task,
            args=(15, 27)
        )

        func, args, kwargs = task_serializer.deserialize_task(payload)
        result = func(*args, **kwargs)

        print("Serialization successful:", isinstance(payload, bytes))
        print("Deserialization successful:", func is not None)
        print("Task result:", result)
        print("Task result correct:", result == 42)

    except Exception as error:
        print("FAIL:", error)

    print("\n========== AUDIT SUMMARY ==========")

    if hasattr(task_serializer, "TaskSerializationError"):
        print("PASS: TaskSerializationError is available")
    else:
        print("ISSUE: TaskSerializationError is missing")

    print("AUDIT COMPLETED")


if __name__ == "__main__":
    run_audit()
