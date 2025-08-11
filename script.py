input_file = input("Enter the file to read from:")
try:
    with open(input_file, "r") as file:
        content = file.read()
        # modify the content
        modified_content = content.upper()
    # write content to new file
    output_file = input("Enter the file to write to:")
    with open(output_file, "w") as output:
        output.write(modified_content)
        print(f"Content written to {output_file}")
except FileNotFoundError:
    print(f"Error: The file '{input_file}' does not exist.")
except IOError:
    print("Error: Could not read or write the file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")