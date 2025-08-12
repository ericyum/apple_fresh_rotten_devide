import os

def find_augmented_files_with_missing_originals(directory_path):
    """
    Finds augmented image files whose corresponding original (non-augmented) file is missing.

    An original file is defined as a .png file that does not start with any of the
    specified augmentation prefixes. An augmented file is one that does.

    Args:
        directory_path (str): The path to the directory containing the image files.

    Returns:
        list: A list of augmented filenames for which the original counterpart is missing.
    """
    augmentation_prefixes = [
        "rotated_by_15_", "rotated_by_30_", "rotated_by_45_",
        "rotated_by_60_", "rotated_by_75_", "saltandpepper_",
        "translation_", "vertical_flip_"
    ]

    all_files = []
    try:
        all_files = os.listdir(directory_path)
    except FileNotFoundError:
        print(f"Error: Directory not found at '{directory_path}'")
        return []
    except Exception as e:
        print(f"An error occurred while listing directory: {e}")
        return []

    existing_original_basenames = set()
    for filename in all_files:
        if filename.endswith(".png"):
            is_augmented = False
            for prefix in augmentation_prefixes:
                if filename.startswith(prefix):
                    is_augmented = True
                    break
            
            if not is_augmented:
                # This is an original file, add its full name to the set
                existing_original_basenames.add(filename)

    augmented_files_with_missing_originals = []
    for filename in all_files:
        if filename.endswith(".png"):
            is_augmented = False
            for prefix in augmentation_prefixes:
                if filename.startswith(prefix):
                    is_augmented = True
                    # Extract the potential original filename
                    # The basename starts from 'Screen'
                    basename_start_index = filename.find("Screen")
                    if basename_start_index != -1:
                        potential_original_filename = filename[basename_start_index:]
                        if potential_original_filename not in existing_original_basenames:
                            augmented_files_with_missing_originals.append(filename)
                        break # Found a prefix, no need to check others

    return augmented_files_with_missing_originals

# Set the path to the directory you want to analyze
target_directory = r"C:\Users\SBA\github\dataset\train\freshapples"

# Get the list of augmented files with missing originals
missing_original_cases = find_augmented_files_with_missing_originals(target_directory)

# Print the results
if missing_original_cases:
    print("Augmented files found whose original (non-augmented) counterpart is missing:")
    for filename in sorted(missing_original_cases):
        print(f"- {filename}")
else:
    print("No augmented files found with missing original counterparts.")
