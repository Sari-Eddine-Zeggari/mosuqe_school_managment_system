from pydantic import BaseModel

class Student(BaseModel):
    personId:int
    educationLevel:str
    active:bool

