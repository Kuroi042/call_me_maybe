from input_loader import load_json

path='../data/input_function/functions_definition.json'
def load_function(path:str):
    all_function =  load_json(path)
    info = []
    for i in all_function:
        params = i["parameters"]
        returns  =  i["returns"]
        params_type ={}
        for j in params:
            params_type[j]= params[j]["type"] #*fill it with the type value
        for k in returns:
            returnvalue = returns[k]
        function_info = {"name": i["name"],"description": i["description"],"params":params_type,"returns":returnvalue}
        info.append(function_info)
    return info

functions = load_function(path)
print(len(functions))
i =0
metadata = ""
while i <len(functions):                           
    function_text = "Function: "+functions[i]["name"]
    function_text+= "\n" + "Description: "+functions[i]["description"]
    function_text+= "\n"+"Parameters:"
    for element in functions[i]["params"]:
        param_desc = functions[i]["params"][element]

        function_text+= "\n  "+element+":"+param_desc

    function_text+= "\n" + "Returns"+":"+ functions[i]["returns"]
    function_text+="\n \n"
    metadata +=function_text
    i+=1

print(metadata)


