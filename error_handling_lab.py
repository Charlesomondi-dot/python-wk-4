# Error Handling Lab
# This program asks the user for a filename and handles errors if it doesn't exist or can't be read.

filename = input("Enter the filename to read: ")

try:
    with open(filename, 'r') as file:
        contents = file.read()
        print("File contents:")
        print(contents)
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except IOError as e:
    print(f"Error reading the file: {e}")
