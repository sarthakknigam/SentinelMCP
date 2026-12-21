from tools.filesystem import resolve_safe_path

test_paths = [
    "sample.txt",
    "notes.md",
    "../.env",
    "../../secret.txt",
    "",
    ".",
    "C:/Users/test/file.txt"
]

for path in test_paths:
    print(f"\nTesting: {path}")

    try:
        result = resolve_safe_path(path)
        print("ALLOWED:", result)

    except ValueError as error:
        print("BLOCKED:", error)