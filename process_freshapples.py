import pandas as pd
import os
import re
import shutil

def process_files(directory_path, csv_path):
    # 2. pandas 데이터 프레임에 csv 불러온다.
    df = pd.read_csv(csv_path)
    df.rename(columns={'Original Filename': 'Current Filename'}, inplace=True)

    # 3. 원본파일명의 문자열 구성은 "Screen Shot" +"날짜" + "at" +시간 +"PM"으로 구성된다.(확장자 제외)
    # 이 이름을 원본파일명이라는 컬럼을 생성해서 데이터프레임에 추가해줘.
    # 원본 파일 문자열 앞에 붙는 문자열은 prefix 문자열인데 prefix를 파일명을 suffix로 변경하고 파일명을 수정해주고, 실제 파일명도 변경해줘.
    # 데이터 프레임에 변경된 파일명 컬럼도 추가해줘.

    # Define augmentation prefixes
    augmentation_prefixes = [
        "rotated_by_15_", "rotated_by_30_", "rotated_by_45_",
        "rotated_by_60_", "rotated_by_75_", "saltandpepper_",
        "translation_", "vertical_flip_"
    ]

    def get_original_basename(filename):
        # Extract the part that looks like "Screen Shot 2018-06-08 at 5.00.35 PM"
        match = re.search(r"(Screen Shot \d{4}-\d{2}-\d{2} at \d{1,2}\.\d{2}\.\d{2} (?:AM|PM))", filename)
        if match:
            return match.group(1)
        return None

    def get_prefix(filename):
        for prefix in augmentation_prefixes:
            if filename.startswith(prefix):
                return prefix
        return ""

    df['Original Basename'] = df['Current Filename'].apply(get_original_basename)

    # Create a new column for the modified filename (prefix as suffix)
    df['Modified Filename'] = ''

    # Perform actual file renaming and update DataFrame
    for index, row in df.iterrows():
        current_filename = row['Current Filename']
        original_basename = row['Original Basename']
        prefix = get_prefix(current_filename)

        if original_basename:
            name_without_ext, ext = os.path.splitext(current_filename)
            if prefix:
                # Remove prefix from name_without_ext to get the base part
                base_part = name_without_ext[len(prefix):]
                new_name_without_ext = f"{base_part}{prefix.rstrip('_')}" # Remove trailing underscore from prefix
            else:
                new_name_without_ext = name_without_ext # No prefix, so no change in name part

            new_filename = f"{new_name_without_ext}{ext}"
            df.at[index, 'Modified Filename'] = new_filename

            # Rename the actual file
            old_path = os.path.join(directory_path, current_filename)
            new_path = os.path.join(directory_path, new_filename)
            if os.path.exists(old_path) and old_path != new_path:
                try:
                    os.rename(old_path, new_path)
                    print(f"Renamed: {current_filename} -> {new_filename}")
                except Exception as e:
                    print(f"Error renaming {current_filename} to {new_filename}: {e}")
            elif not os.path.exists(old_path):
                print(f"Warning: File not found for renaming: {current_filename}")
        else:
            df.at[index, 'Modified Filename'] = current_filename # Keep as is if no basename found
            print(f"Skipping renaming for {current_filename}: Original Basename not found.")


    # 4. 원본 파일과 증식된 파일을 구별하는 컬럼을 추가하고 원본은 1, 데이터 증식된 파일은 0으로 표기한다.
    # (원본 파일명은 파일명안에 rotated, saltandpepper,translation, vertical_flip과 같은 문자열을 포함하지 않아.
    # 만약 이러한 문자열을 포함하고 있다면 데이터 증식된 파일이다.)
    def is_original_file(filename):
        for prefix in augmentation_prefixes:
            if prefix in filename: # Check if any augmentation prefix is present
                return 0 # Augmented
        return 1 # Original

    df['Is Original'] = df['Current Filename'].apply(is_original_file)

    # 5. 원본파일이 없고, 데이터 증식 파일만 있는 경우 파일명에 vertical_flip있는 파일이 1순위 대체파일이고
    # 이 파일도 없으면 salt_and_pepper 문자열이 있는 경우 2순위, translation 문자열이 포함된 순으로 대체제 컬럼을 생성하고 1로 체크 한다.

    df['Is Substitute'] = 0

    # Group by original basename to find missing originals
    grouped = df.groupby('Original Basename')

    for basename, group in grouped:
        if basename is None: # Skip files that don't match the basename pattern
            continue

        # Check if an original file exists for this basename
        original_exists = group['Is Original'].any()

        if not original_exists:
            # No original file, so look for substitutes
            substitute_found = False
            # Priority: vertical_flip, saltandpepper, translation
            priority_prefixes = ["vertical_flip_", "saltandpepper_", "translation_"]

            for p_prefix in priority_prefixes:
                # Find the first file in the group that starts with the current priority prefix
                substitute_candidates = group[group['Current Filename'].str.startswith(p_prefix)]
                if not substitute_candidates.empty:
                    # Mark the first such file as a substitute
                    # Get the index of the first candidate
                    idx_to_mark = substitute_candidates.index[0]
                    df.at[idx_to_mark, 'Is Substitute'] = 1
                    substitute_found = True
                    print(f"Marked {df.at[idx_to_mark, 'Current Filename']} as substitute for missing original {basename}")
                    break # Found a substitute, move to next basename

    # 6. 원본 컬럼에 1이거나, 대체제 컬럼이 1인 파일만 남기고 모두 삭제한다.
    files_to_keep_df = df[(df['Is Original'] == 1) | (df['Is Substitute'] == 1)]
    files_to_delete_df = df[~((df['Is Original'] == 1) | (df['Is Substitute'] == 1))]

    print("\nFiles to keep:")
    print(files_to_keep_df[['Current Filename', 'Is Original', 'Is Substitute']])
    print("\nFiles to delete:")
    print(files_to_delete_df[['Current Filename', 'Is Original', 'Is Substitute']])

    for index, row in files_to_delete_df.iterrows():
        file_to_delete = row['Modified Filename'] # Use Modified Filename for deletion
        file_path = os.path.join(directory_path, file_to_delete)
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
                print(f"Deleted: {file_to_delete}")
            except Exception as e:
                print(f"Error deleting {file_to_delete}: {e}")
        else:
            print(f"Warning: File not found for deletion: {file_to_delete}")

    print(f"\nProcessed {len(df)} files. Kept {len(files_to_keep_df)} files.")

    # Save the processed DataFrame to a new CSV for review
    df.to_csv(os.path.join(os.path.dirname(csv_path), 'processed_freshapples_files.csv'), index=False)
    print(f"Processed DataFrame saved to {os.path.join(os.path.dirname(csv_path), 'processed_freshapples_files.csv')}")

# Define paths
target_directory = r"C:\Users\SBA\github\dataset\train\freshapples"
csv_file = r"C:\Users\SBA\github\dataset\freshapples_file_list.csv"

# Run the processing function
process_files(target_directory, csv_file)
