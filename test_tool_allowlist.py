from server.main import check_tool_permission

test_tools = [
    "ping",
    "read_file_tool",
    "search_files_tool",
    "delete_file_tool",
    "execute_command"
]

for tool in test_tools:
    print(f"\nTesting: {tool}")

    try:
        check_tool_permission(tool)
        print("ALLOWED")

    except PermissionError as error:
        print("BLOCKED:", error)