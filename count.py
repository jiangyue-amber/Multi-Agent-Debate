import os
import re

root_dir = "./debate_history"

pattern = re.compile(r'no[\s_\-]*winners?', re.IGNORECASE)

# Loop through each of the 4 big task folders
for task_folder in os.listdir(root_dir):
    task_path = os.path.join(root_dir, task_folder)
    if not os.path.isdir(task_path):
        continue

    print(f"\nTask folder: {task_folder}")
    total_good, total_bad = 0, 0

    # Walk through every subfolder
    for subdir, _, files in os.walk(task_path):
        good_count, bad_count = 0, 0

        for file in files:
            if file.endswith(".txt"):
                file_path = os.path.join(subdir, file)
                try:
                    with open(file_path, "r", encoding = "utf-8", errors = "ignore") as f:
                        text = f.read()
                        if pattern.search(text):
                            bad_count += 1
                        else:
                            good_count += 1
                except Exception as e:
                    print(f"Error reading {file_path}: {e}")

        # Only print if this folder has any text files
        if good_count + bad_count > 0:
            print(f"   {os.path.relpath(subdir, task_path)}")
            print(f"      Good debates: {good_count}")
            print(f"      Bad debates:  {bad_count}")

        total_good += good_count
        total_bad += bad_count

    print(f"\n{task_folder}")
    print(f"Good debates: {total_good}")
    print(f"Bad debates:  {total_bad}")
