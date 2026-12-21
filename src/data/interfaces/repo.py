from abc import ABC,abstractmethod
class repository(ABC):
    
    @abstractmethod
    def create(self,data: dict)-> bool:
        pass
    
    @abstractmethod
    def readAll(self)->tuple:
        pass
    
    
    @abstractmethod
    def find(self,id:int):
        pass
    
    @abstractmethod
    def update(self,data: dict)-> bool:
        pass
    
    @abstractmethod
    def delete(self,id: int)-> bool:
        pass
