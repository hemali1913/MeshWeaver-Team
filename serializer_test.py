import socket
from task_serializer import serialize_task, deserialize_task  

def add(a, b):
    return a + b     


serialized_data = serialize_task(add, args=(5, 10)) 

print("Serialization successful:", isinstance(serialized_data, bytes))
print("Serialized data size:", len(serialized_data), "bytes")

# Create local sockets
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 0))
server.listen(1)

port = server.getsockname()[1]

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", port))

connection, address = server.accept()

# Send serialized data
client.sendall(serialized_data)

# Receive serialized data
received_data = connection.recv(4096)

print("Socket transfer successful:", received_data == serialized_data)

# Close sockets
client.close()
connection.close()
server.close()

# Deserialize the received data
restored_func, restored_args, restored_kwargs = deserialize_task(received_data)

# Execute the restored task
result = restored_func(*restored_args, **restored_kwargs)

print("Deserialization successful:", restored_func is not None)
print("Restored task result:", result)
print("Task result correct:", result == 15)

print("\n========== TEST SUMMARY ==========")

if (
    isinstance(serialized_data, bytes)
    and received_data == serialized_data
    and restored_func is not None
    and result == 15
):
    print("PASS: Serialization")
    print("PASS: Socket Transfer")
    print("PASS: Deserialization")
    print("PASS: Task Execution")
    print("ALL TESTS PASSED")
else:
    print("TEST FAILED")

    # Additional Test 1: Keyword Arguments
def multiply(a, b):
    return a * b

data = serialize_task(multiply, args=(4,), kwargs={"b": 5})
fn, args, kwargs = deserialize_task(data)

print("\nKeyword Arguments Test:", fn(*args, **kwargs) == 20)


# Additional Test 2: No Arguments
def say_hello():
    return "Hello"

data = serialize_task(say_hello)
fn, args, kwargs = deserialize_task(data)

print("No Arguments Test:", fn(*args, **kwargs) == "Hello")

# Additional Test 3: Invalid Data Test
print("\nInvalid Data Test:")

try:
    deserialize_task(b"invalid data")
    print("FAIL: Invalid data was accepted")
except Exception as e:
    print("PASS: Invalid data rejected")
    print("Error type:", type(e).__name__)