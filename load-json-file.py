import json

baseline_json = "/Users/seannyame/Documents/Python-config-drift-project/baseline.json"
current_json = "/Users/seannyame/Documents/Python-config-drift-project/current.json"


def read_json(json_file):
    with open(json_file,"r") as file: 
        base_data = json.load(file)
    return base_data

print(read_json(baseline_json))
print(read_json(current_json))

    
# def compare_json(json1, joson2):
#     before = read_json(json1)
#     after = read_json(joson2)
    


#     report_dictionary = {}
#     for i in after:
#         print(after[i], before[i],"\n")
#         if after[i] == before[i]: 
#             report_dictionary[i] = {"mismatch": True}
#         else:
#             report_dictionary[i] = {"mismatch": False}
            
#     print(report_dictionary)



# compare_json(baseline_json, current_json)








