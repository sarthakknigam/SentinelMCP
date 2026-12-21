from tools.filesystem import create_file, delete_file, read_file

print("CREATE FILE:")
print(create_file("demo.txt", "Hello from SentinelMCP!"))

print("\nREAD CREATED FILE:")
print(read_file("demo.txt"))

print("\nDELETE FILE:")
print(delete_file("demo.txt"))

print("\nVERIFY DELETION:")
print(read_file("demo.txt"))