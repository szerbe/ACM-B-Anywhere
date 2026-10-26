import json
def json_to_dict(file_name: str) -> dict: 
    with open(file_name) as json_file:
        data = json.load(json_file)
        #print(type(data))
        return data
