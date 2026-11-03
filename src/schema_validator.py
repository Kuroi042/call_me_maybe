import json
from pydantic import BaseModel

class FunctionalCall(BaseModel): 
    name:str
    parameters:dict


object = FunctionalCall(name=123,
                        parameters={"a":2,"b":None} )
print(object.name)
print(object.parameters)