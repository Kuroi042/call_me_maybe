import json
from input_loader import load_json
from pydantic import BaseModel ,ValidationError
#*knows only the parametre must be dict dont check the expected type


generated_call ={"name": "fn_add_numbers", "parameters": 
                 {"a": 10, "b":True}}
#*Python unpacks the dictionary into keyword arguments.
#* ===> FunctionalCall(**generated_call) 
class FunctionalCall(BaseModel): 
    name:str
    parameters:dict


def validate_structure(generated_call):

    try :
        generated_call = FunctionalCall(**generated_call) 
        print(f"good call ,{generated_call}")  
        return generated_call  
    except ValidationError as e: #return None on faillure
       print(f"expection:{e}")
       return None

# print(validate_structure(generated_call))  

#### Custom Validator
def build_function_schema(inputfile):
    all_function = {}
    function_data  =  load_json(inputfile)
    for i in function_data:
        name  =  i["name"]
        params =  i["parameters"]
        params_type= {}
        for j in params:
            params_type[j] =  params[j]["type"]
        all_function[name]=params_type
    return all_function

def name_checker(generated_call, all_function):
    name =  generated_call["name"]
    for i in all_function.keys():
        if name == i:
            print(f"theres a match !! function: {name} ")
            return True
    print(f"No match Fount !!  ")
    return False

def diff_check_function(generated_call, all_function):
    function_gen_name =  generated_call["name"]
    name = name_checker(generated_call,all_function)
    if not name:
        return False
    expected =  all_function[function_gen_name].keys()
    provided =  generated_call["parameters"].keys()
    missing =  expected-provided
    extra = provided - expected
    if missing or  extra:
        if missing:
            print(f"check the missing parameter {missing} ")

        if extra:
            print(f"check the extra  {extra} ")
        return False
    else:
        print("Params Check succesfull !!")
    return True

def error_check_function(generated_call, all_function):
      
    type_mapping = {
    "number": (int, float),
    "string": str}
    function_gen_name =  generated_call["name"]
    function_gen_params =generated_call["parameters"]
    for key, value in function_gen_params.items():
        if key in all_function[function_gen_name]: #check if 
            expected_type = all_function[function_gen_name][key] #*retrieved the expected type
            python_type = type_mapping[expected_type]#*get the value for original function
            if not isinstance(value, python_type):
                return False
            if type(value) is bool and expected_type == "number":
                return False
        
    return True

path = '../data/input_function/functions_definition.json'

def validate_function_call(path:str,generated_call):
    all_function = build_function_schema(path)
    pydantic_check = validate_structure(generated_call)
    if not pydantic_check:
        return False
    generated_call =  pydantic_check.model_dump()
    isvalid = diff_check_function( generated_call,all_function)
    if not isvalid :
        return False
    verdict = error_check_function(generated_call,all_function)
    if not verdict:
        return False
    return True
result  = validate_function_call(path,generated_call)
print(f"result {result}")