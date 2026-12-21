from pydantic import Field,BaseModel

class Person(BaseModel):
    F_name:str 
    L_name:str
    Bod:str