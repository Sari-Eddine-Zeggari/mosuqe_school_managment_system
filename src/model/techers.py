from pydantic import BaseModel

class Techer(BaseModel):
    userID:int
    educationLevel:str
    rank:str
    