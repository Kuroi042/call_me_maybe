from llm_sdk import Small_LLM_Model
import torch
print("SDK imported successfully!")
instance = Small_LLM_Model()
prompt  =  "Add 2 and 3."
encode_token  = instance.encode(prompt)
print(f"encode_token: {encode_token}")
# instance = Small_LLM_Model()
token =  encode_token.to( torch.int64 ).tolist()
print(token)
# print("token[0] ",(token[0]))
logits = instance.get_logits_from_input_ids(token[0]) #*get the list of logits
Logitsmax  =max(logits)  #*max logits
the_logit_index =  logits.index(Logitsmax) #*index of max logit
print(f"lengh: {len(logits)}") #len
print(f"max logits : {Logitsmax}") 
print(f"max_index =  {logits.index(Logitsmax)}")

decodedLogits =  instance.decode(the_logit_index)
print(f" decoded : {decodedLogits}")

print("MODEL LOADED SUCCESSFULLY!")