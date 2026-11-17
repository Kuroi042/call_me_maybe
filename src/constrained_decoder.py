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

namedict = {}
# print(f"len encoded token : {len(encode_token[0])}")
# for i in range(1):
#     # token =instance.decode("}")
#     logits = instance.get_logits_from_input_ids(token[0]) #*get the list of logits
#     logits =  torch.tensor(logits)
    
        # print(i)
    # token[0].append(next_id) ##* get the next index of top_index list
    # print(f"token[0] {token[0]}")
namelist = []
for  i in info:
    namelist.append(i["name"])
    for i in namelist:
        encode_token =  instance.encode(str(i))
        tokenn = encode_token[0].to(torch.int64).tolist()
    namedict[str(i)] = tokenn
print(f"{namedict}")

# decoded_text =  instance.decode(token[0])
# print(f"rsult:{decoded_text}")

