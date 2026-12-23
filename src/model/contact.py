from pydantic import BaseModel

class Contact(BaseModel):
    personID:int
    email:str
    phoneNumber:str
    address:str    
