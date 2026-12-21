from tools.filesystem import search_files, create_file

print("TEST 1: Empty search query")
print(search_files(""))

print("\nTEST 2: Invalid search query")
print(search_files(123))

print("\nTEST 3: Long search query")
print(search_files("a" * 201))

print("\nTEST 4: Valid search query")
print(search_files("sample"))

print("\nTEST 5: Invalid file content")
print(create_file("invalid.txt", 123))

print("\nTEST 6: Valid file creation")
print(create_file("valid.txt", "Hello SentinelMCP"))

print("\nTEST 7: Clean up")
from tools.filesystem import delete_file
print(delete_file("valid.txt"))