from llm_sdk import Small_LLM_Model
import torch
from pathlib import Path
import json
import re
from function_selector import infos , info,final_prompts,all_inputs
## -->here we select the matching function name  based on the generated token 
instance = Small_LLM_Model()
print("SDK imported successfully!")

def extract_element(info, instance):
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
params_dict , function_dict = extract_element(info, instance)
#identifies candidate functions.
def get_matching_functions(generated_token, function_dict: dict):
    matches = []
    genlen = len(generated_token)

    for key, values in function_dict.items():
        if values[:genlen] == generated_token:
            matches.append(key)

    return matches
##compare the token inside each function name token and retuen the re
### -->detects when a complete function name has been generated
def get_next_tokens(generated, function_dict: dict):
    matches = []
    genlen = len(generated)

    for key, values in function_dict.items():
        if values[:genlen] == generated and len(values) > genlen:
            next_token = values[genlen]
            if next_token not in matches:
                matches.append(next_token)
    return matches

#Final return key after get the perfect token+ namefuntcion
def perfect_matche(generated , function_dict):
    for key ,val  in function_dict.items():
        if generated ==  val:
            return key
    return None


# print(perfect_matche(generated , dicto))
#append value to generated to get the function name ex generated = [8822, 1889, 3744] 
#     to use it in get matching to determin the function name
##########################
#append value to input id to  

##using perfect match we assure that we will keep looping until we find the match of the generated token 
# with the token of the functions name , 
#the  token extracted from the "promp+functions" encoded, we store it in input_id
#then we extract the corepondant logits using getlogitsfrominputid Sdk function
#we get the logits and using get_next_token() we get the the next token, 
#now allowed is list of N token , we copy logis to copyligits and we assign -inf to all the logits
## expect the allowed token and we choose the Argmax value and we append it to generated variable,
# we append it to inputid to get related context token , while appending on Generate variable , we the token of the right namefunction
# then we print the key of the appended list , ten we get the name

def prompt_decoder(instance):
    prompt  =  str(final_prompts[0])
    encode_token  = instance.encode(prompt)
    token =  encode_token.to( torch.int64 ).tolist()
    return token

def constraint_decoder_fname(token ,instance ):
    input_ids , generated = token[0].copy() ,[]
    while perfect_matche(generated, function_dict) is None:
        logits = instance.get_logits_from_input_ids(input_ids) #*get the list of logits
        logits =  torch.tensor(logits)
        # allowed containt the token the one value we sdould get from argmax 
        allowed = get_next_tokens(generated, function_dict)
        copylogits =  logits.clone()
        copylogits.fill_(float('-inf'))
        copylogits[allowed]=logits[allowed]
        # if allowed :
        if not allowed:
            break
        values =  torch.argmax(copylogits)
        values =  values.to(torch.int64).item()
        generated.append(values)
        input_ids.append(values)
        name = perfect_matche(generated,function_dict)

    return name

#{!:0} ||| "!" is token  | 0 --> id
#in reverse_vocab we entre the token id and we get the corespondant text 
#in this implemetation is doubt that we have to load the dict each time to find a token 
def reverse_vocab(instance):
    path = Path(instance.get_path_to_vocab_file())
    with open(path, "r", encoding="utf-8")  as file:
        token_toid=  json.load(file)
    id_totoken = {token_id: token for token, token_id in token_toid.items()}
    return id_totoken

def is_valid_number_prefix(gentext:str):
    patt = r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]*)?(?:[eE][+-]?[0-9]*)?"
    return (
        gentext == ""
        or re.fullmatch(patt, gentext) is not None
        or gentext == "-")




token  = prompt_decoder(instance)
name = constraint_decoder_fname(token, instance)
# print(f"name : {name}")
generated_p= []


#gen should contain one token for on  parametre name gen['10','12']
#return all parametre if the gen is empty [] , case for initialisation
def get_matching_params(name, generated_params, params_dict: dict):
    select_params = params_dict[name]
    matchs = []
    genlen = len(generated_params)

    for key, val in select_params.items():
        if val[:genlen] == generated_params:
            matchs.append(key)
    return matchs

#get the next param
def get_next_param_tokens(name, gen, params_dict, completed_params):
    matches = []
    genlen = len(gen)

    for key, values in params_dict[name].items():
        if key in completed_params:
            continue

        if values[:genlen] == gen and len(values) > genlen:
            next_token = values[genlen]
            if next_token not in matches:
                matches.append(next_token)
    return matches

    return matches
#return perfect match based on name of function check the params
def perfect_match_params(gen ,name, paramsdict:dict):
    for key ,val  in paramsdict[name].items():
        if gen ==  val:
            return key
    return None
## we apply the same thing for the params , by passing the name function , and while Allowed is empty
## we get all the params inside the function "get_next_param_tokens" then we search for the logis coresponding the firs params
# # using copylogits  aftr finding argmax we append the value to gen_params and input also , 
# so we can encode a new prompt for next params , ten we keep the same process again , 
# until the perfect_match_params is not None
def params_type_checker(gen_params ):
    for p in gen_params:
        print(f"{p} : {type(p)}")

def param_constraint_decoder(token , instance):
    inputs =  token[0].copy()
    gen_params= []
    completed_params = []
    while perfect_match_params( gen_params,name,params_dict ) is None:
        logits= instance.get_logits_from_input_ids(inputs)
        logits =  torch.tensor(logits)
        allowed =  get_next_param_tokens(name, gen_params,params_dict ,completed_params)
        # print(f"allowed : {allowed}")
        copylogits =  logits.clone()
        copylogits.fill_(float('-inf'))
        copylogits[allowed]=logits[allowed]
        if not allowed:
                break
        values =  torch.argmax(copylogits)
        values =  values.to(torch.int64).item()
        gen_params.append(values)
        inputs.append(values)
        selected_params = perfect_match_params(gen_params, name , params_dict) 
        if selected_params:
            gen_params= []
            completed_params.append(selected_params)
    return completed_params , inputs

def check_params_type(completed_params , info, name):
    list_type= []
    info_dict = {
    item["name"]: item for item in info
    }
    for i in completed_params:
        typo = info_dict[name]["params"][i]
        list_type.append(typo)
    return (list_type)
completed_params, inputs = param_constraint_decoder(token , instance)
verdict = check_params_type(completed_params , info, name)


def get_the_params_values(inputs , instance):
    gen_params = [] #token id 
    allowed = []
    # while is_valid_number_prefix(decode_params) is False:
    logits =  instance.get_logits_from_input_ids(inputs)
    logits = torch.tensor(logits)
    copylogits =  logits.clone()
    sorted_indices = torch.argsort(copylogits, descending=True)

    for candidate in sorted_indices:
        candidate =candidate.item()
        test_params = gen_params + [candidate]
        decoded = instance.decode(test_params)
        if is_valid_number_prefix(str(decoded)) is True:
            allowed.append(candidate)

    print(allowed)
    return allowed
        
            
    # copylogits.fill_(float('-inf'))
    # copylogits[allowed] =    is_valid_number_prefix()
        
allowed = get_the_params_values(inputs , instance)

# test = ["15","-","21.","12.a","--5","1e"]
# for  i in test:
#     print(is_valid_number_prefix(i))