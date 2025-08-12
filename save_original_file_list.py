import os
import csv

def save_file_list_to_csv(directory_path, output_csv_path):
    """
    Lists all files in a given directory and saves their names to a CSV file.

    Args:
        directory_path (str): The path to the directory to scan.
        output_csv_path (str): The absolute path to the output CSV file.
    """
    file_list = []
    try:
        for filename in os.listdir(directory_path):
            if os.path.isfile(os.path.join(directory_path, filename)):
                file_list.append([filename])
    except FileNotFoundError:
        print(f"Error: Directory not found at '{directory_path}'")
        return
    except Exception as e:
        print(f"An error occurred while listing directory: {e}")
        return

    try:
        with open(output_csv_path, 'w', newline='', encoding='utf-8') as csvfile:
            csv_writer = csv.writer(csvfile)
            csv_writer.writerow(['Original Filename'])
            csv_writer.writerows(file_list)
        print(f"Successfully saved file list to {output_csv_path}")
    except Exception as e:
        print(f"An error occurred while writing to CSV: {e}")

# Define the directory to scan and the output CSV file path
target_directory = r"C:\Users\SBA\github\dataset\train\freshapples"
output_csv_file = r"C:\Users\SBA\github\dataset\freshapples_file_list.csv"

# Run the function
save_file_list_to_csv(target_directory, output_csv_file)