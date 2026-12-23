from pydantic import BaseModel

class Admin(BaseModel):
    userID:int
    educationLevel:str