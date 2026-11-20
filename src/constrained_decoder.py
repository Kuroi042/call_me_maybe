from llm_sdk import Small_LLM_Model
import torch
from pathlib import Path
import json
import re
from function_selector import info,final_prompts,all_inputs
print("SDK imported successfully!")
instance = Small_LLM_Model()
# print(type(final_prompts))
prompt  =  str(final_prompts[0])
encode_token  = instance.encode(prompt)
# print(f"encode_token: {encode_token}")
# instance = Small_LLM_Model()
token =  encode_token.to( torch.int64 ).tolist()

# namedict = {}
# param_name= {}
# print(f"len encoded token : {len(encode_token[0])}")
# for i in range(1):
#     # token =instance.decode("}")
#     logits = instance.get_logits_from_input_ids(token[0]) #*get the list of logits
#     logits =  torch.tensor(logits)
    
        # print(i)
    # token[0].append(next_id) ##* get the next index of top_index list
    # print(f"token[0] {token[0]}")
def extract_token(info, instance):
    paramdict = {}
    namedict = {}
    for  i in info: #extract the function names their token id
        encode_token =  instance.encode(str(i["name"]))
        tokenn = encode_token[0].to(torch.int64).tolist()
        namedict[str(i["name"])] = tokenn
        # at this point we have the function-name with thier token 
        param_name= {}
        for  p in i["params"]: #extract params names and its tokens
            encoded_params =  instance.encode(str(p))
            token_params = encoded_params[0].to(torch.int64).tolist()
            param_name[str(p)] =  token_params
            # print(f"{p} : {token_params}") # correct
        paramdict[i["name"]] = param_name #merge the function name and params token 
    return paramdict, namedict
    # print(ultradict)
params_dict , function_dict = extract_token(info, instance)

#{!:0} ||| "!" is token  | 0 --> id
#in reverse_vocab we entre the token id and we get the corespondant text 
#in this implemetation is doubt that we have to load the dict each time to find a token 
def reverse_vocab(instance):
    path = Path(instance.get_path_to_vocab_file())
    with open(path, "r", encoding="utf-8")  as file:
        token_toid=  json.load(file)
    id_totoken = {token_id: token for token, token_id in token_toid.items()}
    return id_totoken

#this function use the returned dict from reverse vocab 
#   and lookup for the value based on the token id 
#   now we have a light implementation of reverse vocab we reverse the json only once
def token_value_lookup(id_totoken:dict, token_id :int):
    print(f" get the token value for {token_id}, : |{id_totoken[token_id]}|")
    # iddict = reverse_vocab(instance)
    # token_id = 10
    # token_value_lookup(iddict ,token_id =  token_id)
#now we are facing a struggle " {" " may not be represented as we thought
# token" " " + token"}" | instead the tokenizer have a single token representing the text
# schema_validator.py → validates the final generated result.

# A prefix doesn't need to be complete JSON to be valid.
#  It only needs to be possible to complete it into valid JSON.
# print(info[0])
# generated_text = [12,-5,3.14,3,"1e","--",1..2,"hello"]
##### info has schema information a-> number
##### parametr_token  has token info a = [64]
#--------------------> is_valid_number_prfix will help on choosing the correct value
# that we will assign to the params
def is_valid_number_prefix(gentext:str):
    patt = r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]*)?(?:[eE][+-]?[0-9]*)?"
    return (
        gentext == ""
        or re.fullmatch(patt, gentext) is not None
        or gentext == "-"
    )
# print(function_dict)
funct = [8822]
# [8822, 2891, 32964]
# [8822, 1889, 3744]
# [8822, 1889, 3904]
# [8822, 3062, 39794, 12993]
# [8822, 5228, 7660, 3904, 6615, 41832]

def get_matching_functions(generated_token, function_dict: dict):
    matches = []
    genlen = len(generated_token)

    for key, values in function_dict.items():
        if values[:genlen] == generated_token:
            matches.append(key)

    return matches

def get_next_tokens(generated, function_dict: dict):
    matches = []
    genlen = len(generated)

    for key, values in function_dict.items():
        if values[:genlen] == generated and len(values) > genlen:
            next_token = values[genlen]
            if next_token not in matches:
                matches.append(next_token)

    return matches

print(get_next_tokens(funct , function_dict ))