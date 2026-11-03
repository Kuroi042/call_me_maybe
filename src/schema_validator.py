import json
from pydantic import BaseModel

class FunctionalCall(BaseModel): 
    name:str
    parameters:dict


object = FunctionalCall(name="hello",
                        parameters={"a":2,"b":None} )
print(object.name)
print(object.parameters)