from pydantic import BaseModel

class User(BaseModel):
    personId:int
    username:str
    password:str
    Role:str
    active:bool