# File Read & Write Challenge
# This program reads a file, converts its contents to uppercase, and writes to a new file.

input_filename = input("Enter the name of the file to read: ")
output_filename = input("Enter the name of the new file to write: ")

try:
    with open(input_filename, 'r') as infile:
        contents = infile.read()
        modified_contents = contents.upper()
    with open(output_filename, 'w') as outfile:
        outfile.write(modified_contents)
    print(f"Modified contents written to {output_filename}")
except FileNotFoundError:
    print(f"Error: The file '{input_filename}' does not exist.")
except IOError as e:
    print(f"Error reading or writing file: {e}")
