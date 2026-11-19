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
    token_toid=  json.load(file)
print(type(token_toid))
print(len(token_toid))
# print(f"key type : {type(next(iter(token_toid.keys())))} value type: {type(next(iter(data.values())))}")
id_totoken = {token_id: token for token, token_id in token_toid.items()}
print(id_totoken)
# print(mergepath)
# print(tokenizer)