import json

def filter_json_entries(input_filename, output_filename, substrings):
    filtered_entries = []
    with open(input_filename, 'r') as file:
        for line in file:
            try:
                json_data = json.loads(line)
                path = json_data.get('data', {}).get('path', '')
                if not any(substring in path for substring in substrings):
                    filtered_entries.append(json_data)
            except Exception as e:
                print(e)

    with open(output_filename, 'w') as outfile:
        for entry in filtered_entries:
            json.dump(entry, outfile)
            outfile.write('\n')

if __name__ == '__main__':
    substrings =["/home/neamtiu/.local/", "/home/neamtiu/Desktop/ma234/Trace_ND_Source/Test/Pysa/pysa/lib/"]
    input_file = "Vehicle/pysa-runs/call-graph.json"
    output_file = "Vehicle/pysa-runs/call-graph-trim.json"
    filter_json_entries(input_file, output_file, substrings)
