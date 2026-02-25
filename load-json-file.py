import json

baseline_json = "/Users/seannyame/Documents/Python-config-drift-project/baseline.json"
current_json = "/Users/seannyame/Documents/Python-config-drift-project/current.json"


def read_json(json_file):
    with open(json_file,"r") as file: 
        base_data = json.load(file)
    print(json.dumps(base_data))

read_json(baseline_json)
read_json(current_json)
    






