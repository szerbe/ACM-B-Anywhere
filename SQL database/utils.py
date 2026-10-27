import json
def json_to_dict(file_name: str) -> dict: 
    with open(file_name) as json_file:
        data = json.load(json_file)
        #print(type(data))
        return data
def print_list_of_tuples_on_separate_lines(l: list[tuple]) -> None:
    for tup in l:
        print(tup)