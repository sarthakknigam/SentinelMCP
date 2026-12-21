ALLOWED_TOOLS = {
    "ping",
    "read_file_tool",
    "search_files_tool"
}
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from mcp.server import MCPServer

from tools.filesystem import read_file, search_files

#initlize the server
mcp =MCPServer("SentinelMCP")

@mcp.tool()
def ping() -> str:
    check_tool_permission("ping")
    """Check whether SentinelMCP is running."""
    return "SentinelMCP is running successfully"


@mcp.tool()
def read_file_tool(relative_path: str) -> dict:
    check_tool_permission("read_file_tool")
    """Read a file from the permitted workspace."""
    return read_file(relative_path)


@mcp.tool()
def search_files_tool(query: str) -> dict:
    check_tool_permission("search_files_tool")
    """Search files inside the permitted workspace."""
    return search_files(query)

if __name__ == "__main__":
    mcp.run()

def check_tool_permission(tool_name: str) -> None:
    """Allow only explicitly approved tools."""

    if tool_name not in ALLOWED_TOOLS:
        raise PermissionError(
            f"Access denied: Tool '{tool_name}' is not allowed."
        )