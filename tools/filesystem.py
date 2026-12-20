from pathlib import Path

# Define the permitted workspace directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = (PROJECT_ROOT / "workspace").resolve()

# Directories that should not be searched
EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    "node_modules"
}


def resolve_safe_path(relative_path: str) -> Path:
    """Resolve a path while restricting access to the workspace."""

    target = (WORKSPACE / relative_path).resolve()

    if not target.is_relative_to(WORKSPACE):
        raise ValueError("Access denied: Path is outside the workspace.")

    return target


def read_file(relative_path: str) -> dict:
    """Read a file from the permitted workspace."""

    try:
        file_path = resolve_safe_path(relative_path)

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

    if not query or not query.strip():
        return {"success": False, "error": "Search query cannot be empty."}

    try:
        results = []

        for file_path in WORKSPACE.rglob("*"):

            if any(part in EXCLUDED_DIRS for part in file_path.parts):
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
