# error_handling_lab.py

try:
    filename = input("Enter the filename to read: ")
    with open(filename, "r") as f:
        content = f.read()
        print("\n📄 File content:\n")
        print(content)

except FileNotFoundError:
    print("❌ Error: The file does not exist. Please check the filename.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
