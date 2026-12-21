import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from mcp.server import MCPServer

from tools.filesystem import read_file, search_files

#initlize the server
mcp =MCPServer("SentinelMCP")

@mcp.tool()
def ping() ->str:
    """Check whether seninelMCP is running"""
    return "SentinelMCP is running successfully"


@mcp.tool()
def read_file_tool(relative_path: str) -> dict:
    """Read a file from the permmitted workspace."""
    return read_file(relative_path)

@mcp.tool()
def search_files_tool(query: str) -> dict:
    """Search for files inside the permitted workspace."""
    return search_files(query)

if __name__ == "__main__":
    mcp.run()