from llm_sdk import Small_LLM_Model

print("SDK imported successfully!")
instance = Small_LLM_Model()
prompt  =  "Add 2 and 3."
encode_token  = instance.encode(prompt)
print(f"encode_token: {encode_token}")
# instance = Small_LLM_Model()
decodedtext  =  instance.decode(encode_token)
print(decodedtext)

print("MODEL LOADED SUCCESSFULLY!")