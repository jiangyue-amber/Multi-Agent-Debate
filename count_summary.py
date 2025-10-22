import os
import re
from openpyxl import Workbook

root_dir = "./debate_history"
pattern = re.compile(r'no[\s_\-]*winners?', re.IGNORECASE)

wb = Workbook()
ws = wb.active
ws.title = "Debate Summary"

ws.append(["Task Folder", "Subfolder", "Good Count", "Bad Count", "Good Files", "Bad Files"])

for task_folder in os.listdir(root_dir):
    task_path = os.path.join(root_dir, task_folder)
    if not os.path.isdir(task_path):
        continue

    for subdir, _, files in os.walk(task_path):
        txt_files = [f for f in files if f.endswith(".txt")]
        if not txt_files:
            continue

        good_files, bad_files = [], []

        for file in txt_files:
            file_path = os.path.join(subdir, file)
            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    text = f.read()
                    if pattern.search(text):
                        bad_files.append(file)
                    else:
                        good_files.append(file)
            except Exception as e:
                print(f"Error reading {file_path}: {e}")

        good_count = len(good_files)
        bad_count = len(bad_files)
        rel_path = os.path.relpath(subdir, root_dir)

        ws.append([
            task_folder,
            os.path.relpath(subdir, task_path),
            good_count,
            bad_count,
            ", ".join(good_files),
            ", ".join(bad_files)
        ])

output_path = "debate_summary.xlsx"
wb.save(output_path)
