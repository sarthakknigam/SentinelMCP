from tools.filesystem import resolve_safe_path

test_paths = [
    "sample.txt",
    ".git/config",
    ".venv/pyvenv.cfg",
    "__pycache__/test.pyc",
    "node_modules/package.json",
    "workspace_notes.txt"
]

for path in test_paths:
    print(f"\nTesting: {path}")

    try:
        result = resolve_safe_path(path)
        print("ALLOWED:", result)

    except ValueError as error:
        print("BLOCKED:", error)