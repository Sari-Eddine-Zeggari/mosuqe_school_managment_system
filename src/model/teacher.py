from pydantic import BaseModel

class Teacher(BaseModel):
    userId:int
    educationLevel:str
    rank:str
    