# file_read_write.py

# Read from input.txt
with open("input.txt", "r") as f:
    content = f.read()

# Modify the text (e.g., make uppercase)
modified_content = content.upper()

# Write to new file
with open("output.txt", "w") as f:
    f.write("Modified Content:\n")
    f.write(modified_content)

print("✅ File has been read, modified, and written to output.txt")
