import json
import shutil
import os



def filterJ(file_path, filter_callable):
    directory, filename = os.path.split(file_path)
    name, ext = os.path.splitext(filename)
    new_filename = f"{name}_original{ext}"
    new_filepath = os.path.join(directory, new_filename)
    if not os.path.exists(new_filepath):
        shutil.copyfile(file_path, new_filepath)
    
    
    with open(file_path, 'r') as file:
        lines = file.readlines()
    
    filtered_entries = []

    for line in lines:
        try:
            entry = json.loads(line)
            if "data" not in entry:
                filtered_entries.append(line)
                continue
            data = entry["data"]
            callable = data["callable"]
            if callable.startswith(filter_callable):
                filtered_entries.append(line)

        except json.JSONDecodeError:
            print(f"Skipping invalid JSON entry: {line}")
    
    with open(file_path, 'w') as file:
        for entry in filtered_entries:
            file.write(entry)
            

