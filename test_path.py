from pathlib import Path

# Create and write to a file
test_file = Path("sample.txt")
test_file.write_text("Testing pathlib!")

# Read it back and print
print(test_file.read_text())

