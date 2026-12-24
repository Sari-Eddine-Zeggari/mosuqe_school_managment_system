from pydantic import BaseModel

class Contact(BaseModel):
    personId:int
    email:str
    phoneNumber:str
    address:str    
