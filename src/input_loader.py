import json

def load_json(path:str):
    with open(path,'r',encoding='utf-8')as file:
        data =  json.load(file)
    return data
all_function = {}
prompt =  load_json('../data/input_function/function_calling_tests.json')
fonction = load_json(('../data/input_function/functions_definition.json'))
for i in fonction:
        name  = i["name"]
        params = i["parameters"] #a .b
        parameters_types ={}
        for j in params:
            parameters_types[j]=   params[j]["type"]
        all_function[name]= parameters_types
        input =f"""{all_function}"""
print(input)
# print(input)