import json

def load_json(path:str):
    with open(path,'r',encoding='utf-8')as file:
        data =  json.load(file)
    return data

prompt =  load_json('../data/input_function/function_calling_tests.json')
fonction = load_json(('../data/input_function/functions_definition.json'))
# for item in prompt:
#     print(item["prompt"])
# # for i in fonction: 
# #     Name  =  i["name"]
# #     print(f"Function:{Name}")
# #     description =  i["description"]
# #     print(f"Description: {description}")
# #     params = i["parameters"]
# #     returns = i["returns"]
# #     for param , details  in params.items():
# #         print(f"Parametre:{param} || type:{details["type"]}")
# #     return_type =i["returns"]["type"]
# #     print(f" - Returm type :{return_type}")
# #     print("-"*32)
# for func in fonction:
#     Name = func["name"]
