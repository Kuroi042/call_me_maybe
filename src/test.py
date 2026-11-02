from input_loader import load_json
import json


function =  load_json('../data/input_function/functions_definition.json')
prompt =  load_json('../data/input_function/function_calling_tests.json')
 
user_fonctions = [f for f in function]
 
for i in prompt:
    input = f"""
        user_function:
            {user_fonctions}
        user_prompt:
        {i["prompt"]}    
    """
    print(input)