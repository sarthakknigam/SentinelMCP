from tools.filesystem import read_file

test_files = [
    "sample.txt",
    ".env",
    "credentials.json",
    "secrets.txt"
]

for file in test_files:
    print(f"\nTesting: {file}")
    print(read_file(file))