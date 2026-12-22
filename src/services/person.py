
from data.people import ClsPeople as p
import data.interfaces.repo as rep
import asyncio

class Pesron(rep.repository):
    
    def createAsync(self,data: dict):
        return  p().createAsync(data)
    
    def readAllAsync(self):
        return  p().readAllAsync()
    
    def findAsync(self,id:int):
        if id <= 0 : return None
        return p().findAsync(id)

    def updateAsync(self,id:int,data:dict):
        return p().updateAsync(id,data)
    
    def deleteAsync(self,id:int):
        if id <= 0 : return False
        return  p().deleteAsync(id)



