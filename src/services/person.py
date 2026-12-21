
from data.people import ClsPeople as p
import data.interfaces.repo as rep

class Pesron(rep.repository):
    
    def create(self,data: dict):
        return p().create()
    
    def readAll(self):
        return p().readAll()
    
    def find(self,id:int):
        if id <= 0 : return None
        return p().find(id)

    def update(self,data:dict):
        return p().update(data)
    
    def delete(self,id:int):
        if id <= 0 : return False
        return p().delete(id)



