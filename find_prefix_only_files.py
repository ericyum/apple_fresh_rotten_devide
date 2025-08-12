import os

def find_prefix_only_files(directory_path):
    """
    Finds files in a directory that do not contain 'Screen' in their basename,
    implying they are 'prefix-only' files based on the previous operation.

    Args:
        directory_path (str): The path to the directory to scan.

    Returns:
        list: A list of filenames that are considered 'prefix-only'.
    """
    prefix_only_files = []
    if not os.path.exists(directory_path):
        print(f"Error: Directory not found at '{directory_path}'")
        return []

    for filename in os.listdir(directory_path):
        # Check if 'Screen' is NOT in the filename (case-sensitive)
        if "Screen" not in filename:
            prefix_only_files.append(filename)
            
    return prefix_only_files

# Set the path to the directory you want to analyze
target_directory = r"C:\Users\SBA\github\dataset\train\freshapples_rec"

# Get the list of prefix-only files
files_without_basename = find_prefix_only_files(target_directory)

# Print the results
if files_without_basename:
    print("Files found without 'Screen' in their name (prefix-only files):")
    for filename in sorted(files_without_basename):
        print(f"- {filename}")
else:
    print("No files found without 'Screen' in their name in the specified directory.")
