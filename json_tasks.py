import json
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample-data.json")

print("File path:", file_path)

# Read raw text to debug hidden chars / empty file
with open(file_path, "r", encoding="utf-8-sig") as f:  # utf-8-sig removes BOM if it exists
    raw = f.read()

print("Raw length:", len(raw))
print("Raw start repr:", repr(raw[:50]))

# If file is empty -> stop with clear message
if not raw.strip():
    raise ValueError("sample-data.json is empty or contains only spaces/newlines.")

data = json.loads(raw)  # parse from string
print("Read from JSON:", data)

data["university"] = "KBTU"

output_path = os.path.join(base_dir, "output.json")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Data written to output.json")