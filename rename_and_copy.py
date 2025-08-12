import os
import shutil

def rename_and_copy_files(source_dir, dest_dir):
    """
    Renames files by moving the prefix to after the basename and copies them
    to a new directory.

    Args:
        source_dir (str): The path to the source directory.
        dest_dir (str): The path to the destination directory.
    """
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
        print(f"Created destination directory: {dest_dir}")

    for filename in os.listdir(source_dir):
        if filename.endswith(".png"):
            try:
                # Split filename into name and extension
                name, ext = os.path.splitext(filename)

                # Find the start of the 'basename' (which is 'Screen')
                basename_start_index = name.find("Screen")

                if basename_start_index != -1:
                    prefix = name[:basename_start_index]
                    basename = name[basename_start_index:]

                    # Construct the new filename: basename + prefix + extension
                    new_filename = f"{basename}{prefix}{ext}"

                    source_path = os.path.join(source_dir, filename)
                    dest_path = os.path.join(dest_dir, new_filename)

                    shutil.copy2(source_path, dest_path)
                    print(f"Copied and renamed: {filename} -> {new_filename}")
                else:
                    print(f"Skipping {filename}: 'Screen' not found in filename.")
            except Exception as e:
                print(f"Error processing file {filename}: {e}")

# Define source and destination directories
source_directory = r"C:\Users\SBA\github\dataset\train\freshapples"
destination_directory = r"C:\Users\SBA\github\dataset\train\freshapples_rec"

# Run the function
rename_and_copy_files(source_directory, destination_directory)
