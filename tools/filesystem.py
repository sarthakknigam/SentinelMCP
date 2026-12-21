from pathlib import Path

# Define the permitted workspace directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = (PROJECT_ROOT / "workspace").resolve()

# Directories that should not be searched
EXCLUDED_DIRS = { # not allowed to be searched 
    ".git",
    ".venv",
    "__pycache__",
    "node_modules"
}
SENSITIVE_FILES = { # not allowed to be accessed even if in the allowed workspace.
    ".env",
    "credentials.json",
    "secrets.txt",
    "id_rsa",
    "id_ed25519"
}


def resolve_safe_path(relative_path: str) -> Path:
    """
    Resolve a requested path while restricting access
    to the permitted workspace.
    """

    if not isinstance(relative_path, str):
        raise ValueError("Path must be a string.")

    if not relative_path.strip():
        raise ValueError("Path cannot be empty.")

    if "\0" in relative_path:
        raise ValueError("Invalid path.")

    requested_path = Path(relative_path)

    if requested_path.is_absolute():
        raise ValueError("Absolute paths are not allowed.")

    # Block restricted directories
    if any(part.lower() in EXCLUDED_DIRS for part in requested_path.parts):
        raise ValueError("Access denied: Restricted directory.")

    target = (WORKSPACE / requested_path).resolve()

    if not target.is_relative_to(WORKSPACE):
        raise ValueError("Access denied: Path is outside the workspace.")

    if target == WORKSPACE:
        raise ValueError("Workspace root cannot be accessed directly.")

    return target

def check_sensitive_file(file_path: Path) -> None:
    """Block access to sensitive files."""

    if file_path.name.lower() in {
        name.lower() for name in SENSITIVE_FILES
    }:
        raise ValueError(
            "Access denied: Sensitive file access is restricted."
        )

    
def read_file(relative_path: str) -> dict:
    """Read a file from the permitted workspace."""
    try:
        file_path = resolve_safe_path(relative_path)
        check_sensitive_file(file_path)

        if not file_path.exists():
            return {"success": False, "error": "File not found."}

        if not file_path.is_file():
            return {"success": False, "error": "Path is not a file."}

        if file_path.stat().st_size > 1_000_000:
            return {"success": False, "error": "File exceeds 1 MB limit."}

        content = file_path.read_text(encoding="utf-8")
        return {
            "success": True,
            "file": relative_path,
            "content": content
        }
    except (ValueError, OSError, UnicodeError) as error:
        return {"success": False, "error": str(error)}

    
def search_files(query: str) -> dict:
    """Search filenames inside the permitted workspace."""

    if not isinstance(query, str):
        return {
            "success": False,
            "error": "Search query must be a string."
        }
    if not query.strip():
        return {
            "success": False,
            "error": "Search query cannot be empty."
        }
    if len(query) > 200:
        return {
            "success": False,
            "error": "Search query exceeds 200 characters."
        }
    try:
        results = []

        for file_path in WORKSPACE.rglob("*"):
            if any(part.lower() in EXCLUDED_DIRS for part in file_path.parts):
                continue

            if not file_path.is_file():
                continue

            if query.lower() in file_path.name.lower():
                results.append(
                    str(file_path.relative_to(WORKSPACE))
                )

        return {
            "success": True,
            "query": query,
            "results": results,
            "count": len(results)
        }

    except OSError as error:
        return {"success": False, "error": str(error)}


def create_file(relative_path: str, content: str) -> dict:
    """Create a new file inside the permitted workspace."""

    # Validate content type
    if not isinstance(content, str):
        return {
            "success": False,
            "error": "File content must be a string."
        }

    # Restrict file size to 1 MB
    if len(content.encode("utf-8")) > 1_000_000:
        return {
            "success": False,
            "error": "Content exceeds 100 MB limit."
        }

    try:
        file_path = resolve_safe_path(relative_path)

        # Check whether the parent directory exists
        if not file_path.parent.exists():
            return {
                "success": False,
                "error": "Parent directory does not exist."
            }

        # Prevent overwriting existing files
        if file_path.exists():
            return {
                "success": False,
                "error": "File already exists."
            }

        # Create file without overwriting
        with file_path.open("x", encoding="utf-8") as file:
            file.write(content)

        return {
            "success": True,
            "message": "File created successfully.",
            "file": relative_path
        }

    except (ValueError, OSError, UnicodeError) as error:
        return {
            "success": False,
            "error": str(error)
        }

def delete_file(relative_path: str) -> dict:
    """Delete a file inside the permitted workspace."""

    try:
        file_path = resolve_safe_path(relative_path)

        if not file_path.exists():
            return {
                "success": False,
                "error": "File not found."
            }

        if not file_path.is_file():
            return {
                "success": False,
                "error": "Path is not a file."
            }

        file_path.unlink()

        return {
            "success": True,
            "message": "File deleted successfully.",
            "file": relative_path
        }

    except (ValueError, OSError) as error:
        return {
            "success": False,
            "error": str(error)
        }