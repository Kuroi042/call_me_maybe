from llm_sdk import Small_LLM_Model
import torch
from pathlib import Path
import json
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
def reverse_vocab(instance, token_id:int):
    path = Path(instance.get_path_to_vocab_file())
    with open(path, "r", encoding="utf-8")  as file:
        token_toid=  json.load(file)
    id_totoken = {token_id: token for token, token_id in token_toid.items()}
    print(f" get the token value for {token_id}, : |{id_totoken[token_id]}|")

token_id = 10
reverse_vocab(instance=instance , token_id =  token_id)
