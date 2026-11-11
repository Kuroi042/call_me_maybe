from llm_sdk import Small_LLM_Model
import torch
print("SDK imported successfully!")
instance = Small_LLM_Model()
prompt  =  "Add 2 and 3."
encode_token  = instance.encode(prompt)
print(f"encode_token: {encode_token}")
# instance = Small_LLM_Model()
token =  encode_token.to( torch.int64 ).tolist()
# print(token)
# Logitsmax  =max(logits)  #*max logits
for i in range(10):
    logits = instance.get_logits_from_input_ids(token[0]) #*get the list of logits
    logits =  torch.tensor(logits)
    top_values, top_index =  torch.topk(logits, k=1)
    # print(int(top_index[0]))
    next_id =  int(top_index[0])
    print(f"token[0] {token[0]}")
    token[0].append(next_id)
decoded_text =  instance.decode(token[0])
print(decoded_text)

    



# for i , j  in zip(token_ids, values_list):
#     val = instance.decode([i])
#     print(f"rank token id {i} , {val}  , value = {j}")

# print("MODEL LOADED SUCCESSFULLY!")