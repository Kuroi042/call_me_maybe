from llm_sdk import Small_LLM_Model
import torch
from function_selector import infos , final_prompts,all_inputs
print("SDK imported successfully!")
instance = Small_LLM_Model()
print(type(final_prompts))
prompt  =  str(final_prompts[0])
encode_token  = instance.encode(prompt)
print(f"encode_token: {encode_token}")
# instance = Small_LLM_Model()
token =  encode_token.to( torch.int64 ).tolist()
# print(token)
# Logitsmax  =max(logits)  #*max logits
print(f"len encoded token : {len(encode_token[0])}")
for i in range(10):
    logits = instance.get_logits_from_input_ids(token[0]) #*get the list of logits
    logits =  torch.tensor(logits)
    top_values, top_index =  torch.topk(logits, k=1)
    next_id =  int(top_index[0])
    token[0].append(next_id) ##* get the next index of top_index list
    print(f"token[0] {token[0]}")
    
print(f"len token[0]:  {len(token[0])}")
decoded_text =  instance.decode(token[0])
print(f"rsult:{decoded_text}")

    



# for i , j  in zip(token_ids, values_list):
#     val = instance.decode([i])
#     print(f"rank token id {i} , {val}  , value = {j}")

# print("MODEL LOADED SUCCESSFULLY!")