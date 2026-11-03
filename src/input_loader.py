import json

def load_json(path:str):
    with open(path,'r',encoding='utf-8')as file:
        data =  json.load(file)
    return data
#*llm gen function
generated_call = {
    "name": "fn_add_numbers",
    "parameters": {
        "a": "hello",
        "b": 3
    }
}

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

#*get the name function from each the gen and all function json
function_name = generated_call["name"]
#*get the function name +  key ==> gets the function parametres values 

# expected = all_function[function_name].keys()
# provided = generated_call["parameters"].keys()

generated_values =  generated_call["parameters"]
for key, value in generated_values.items():
    if key in all_function[function_name]: #check if 
        print(f"{key} expected:type({all_function[function_name][key]})  , actual: {type(value)}")
    else:
         print(f"{key} is unexpected params ")


