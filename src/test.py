from input_loader import load_json
# from constrained_decoder import instance
from llm_sdk import Small_LLM_Model
import json
from pathlib import Path
instance  =  Small_LLM_Model()
prompt  =  str("{")
path = instance.get_path_to_vocab_file() # {"hello": 12345}
mergepath  =  instance.get_path_to_merges_file()# explain how text gets split into tokens
tokenizer =  instance.get_path_to_tokenizer_file() # the tokenizer's configuration and processing information

path  =  Path(path)

with open(path , 'r', encoding='utf-8') as file:
    token_toid=  json.load(file) # text -> id
# print(type(token_toid))
#we reverse the dict from token->id  --->  id->token 
#in order to translate A Token ID the produced by the model into ---> text
# #model generate 92 we can retrieve the corresponding token to text  
# print(f"key type : {type(next(iter(token_toid.keys())))} value type: {type(next(iter(data.values())))}")
id_totoken = {token_id: token for token, token_id in token_toid.items()}
# print(id_totoken.items()) #id-> text


# {"name"

# Can still be completed into valid JSON.


# Invalid prefix
# {"name": }

# Cannot be repaired by appending more characters.

# print(mergepath)
# # print(tokenizer)


# Our implementation roadmap
# 1. Tokenizer inspection Completed
   
   
#    Load vocabulary, reverse it, understand token IDs and token representations.
# 2. Build prefix-validity checking
   
#    Determine whether generated text can still become valid JSON following our function schema.
# 3. Candidate token filtering
   
#    Test candidate tokens and reject invalid continuations.
# 4. Logits masking
   
#    Assign -inf to invalid candidates.
# 5. Generation loop
   
#    Select valid tokens repeatedly until the function call is complete.
# 6. Final validation and output
   
#    Validate the generated function call and save the results.

{
  "hello": 12345,
  "world": 23456,
  "{": 92,
  "}": 90
}

# schema_validator.py → validates the final generated result.
# prefix_validator → checks every candidate continuation during generation.
