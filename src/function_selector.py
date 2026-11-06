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


def metadata_extractor(info):
    print(len(info))
    i =0
    metadata = ""
    while i <len(info):                           
        function_text = "Function: "+info[i]["name"]
        function_text+= "\n" + "Description: "+info[i]["description"]
        function_text+= "\n"+"Parameters:"
        for element in info[i]["params"]:
            param_desc = info[i]["params"][element]

            function_text+= "\n  "+element+":"+param_desc

        function_text+= "\n" + "Returns"+":"+ info[i]["returns"]
        function_text+="\n \n"
        metadata +=function_text
        i+=1
    return metadata


info  = load_function(path)
infos = metadata_extractor(info)
input = load_json('../data/input_function/function_calling_tests.json')
# instruction = info + prompt
prompts = []
# final_prompt =[]
final_prompts= []

for i in input:
    prompt =  i["prompt"]
    prompts.append(prompt)

for j in prompts:
    final_prompt = infos + "\n" "User request: " + j
    final_prompts.append(final_prompt)

print(len(prompts))
print(len(final_prompts))
print(final_prompts[0])
