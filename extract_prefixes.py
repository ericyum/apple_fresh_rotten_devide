import os

def extract_unique_prefixes(directory_path):
    """
    Extracts unique prefixes from filenames in a given directory.

    A prefix is defined as the part of the filename before the 'Screen' keyword.
    The function targets files ending with '.png'.

    Args:
        directory_path (str): The path to the directory to scan.

    Returns:
        set: A set of unique prefixes found.
    """
    prefixes = set()
    try:
        for filename in os.listdir(directory_path):
            if filename.endswith(".png"):
                # Find the start of the 'basename'
                basename_start = filename.find("Screen")
                if basename_start > 0:
                    # Extract the prefix, which is the part before the basename
                    prefix = filename[:basename_start]
                    prefixes.add(prefix)
    except FileNotFoundError:
        print(f"Error: Directory not found at '{directory_path}'")
        return set()
    except Exception as e:
        print(f"An error occurred: {e}")
        return set()
        
    return prefixes

# Set the path to the directory you want to analyze
target_directory = r"C:\Users\SBA\github\dataset\train\freshapples"

# Get the unique prefixes
unique_prefixes = extract_unique_prefixes(target_directory)

# Print the results
if unique_prefixes:
    print("Unique prefixes found:")
    for prefix in sorted(list(unique_prefixes)):
        print(f"- '{prefix}'")
else:
    print("No unique prefixes found or the directory is empty/doesn't exist.")

