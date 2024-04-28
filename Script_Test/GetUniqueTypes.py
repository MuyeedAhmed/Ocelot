def get_unique_lines_from_file(file_path):
    try:
        with open(file_path, 'r') as file:
            # Read all lines in the file
            lines = file.readlines()
        
        # Remove duplicates by converting to a set, then back to a list
        unique_lines = list(set(lines))
        
        # Sort the list to maintain a consistent order
        unique_lines.sort()
        
        return unique_lines
    except FileNotFoundError:
        return "The file does not exist."
    except Exception as e:
        return f"An error occurred: {e}"

# Example usage
file_path = 'Types.txt'
unique_lines = get_unique_lines_from_file(file_path)

# Print each unique line
for line in unique_lines:
    print(line.strip())  # Using strip() to remove newline characters from the end of each line
