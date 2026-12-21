import data.interfaces.repo as rep
from model.person import Person as p

class ClsPeople(rep.repository):
    
    def create(self,data: dict):
        return True
    
    def readAll(self)-> tuple:
        return [
                p(F_name='habib',L_name='zekkour',Bod='2011-05-04')
        ]
    
    def find(self,id:int):
        pass

    def update(self,data:dict):
        pass

    def delete(self, id:int):
        pass



