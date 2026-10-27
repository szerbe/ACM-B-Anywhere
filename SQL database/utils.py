import json
def json_to_dict(file_name: str, path_is_relative_to_script=False) -> dict: 
    if path_is_relative_to_script:
        #This attribution is for the parsing the file path, NOT for the whole function
        # Source - https://stackoverflow.com/a/918178
        # Posted by Jason Baker, modified by community. See post 'Timeline' for change history
        # Retrieved 2026-10-27, License - CC BY-SA 4.0
        import os
        dirname = os.path.dirname(__file__)
        file_name = os.path.join(dirname, file_name)
    with open(file_name) as json_file:
        data = json.load(json_file)
        #print(type(data))
        return data
def print_list_of_tuples_on_separate_lines(l: list[tuple]) -> None:
    for tup in l:
        print(tup)