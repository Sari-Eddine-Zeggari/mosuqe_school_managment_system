from pydantic import BaseModel

class User(BaseModel):
    personID:int
    username:str
    password:str
    Role:str
    active:bool