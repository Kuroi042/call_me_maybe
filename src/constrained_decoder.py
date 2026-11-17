from llm_sdk import Small_LLM_Model
import torch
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

print(function_dict)
print('*'*10)
print(params_dict)


