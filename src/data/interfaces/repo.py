from abc import ABC,abstractmethod
class repository(ABC):
    
    @abstractmethod
    def createAsync(self,data: dict):
        pass
    
    @abstractmethod
    def readAllAsync(self)-> tuple:
        pass
    
    
    @abstractmethod
    def findAsync(self,id:int):
        pass
    
    @abstractmethod
    def updateAsync(self,id: int,data: dict):
        pass
    
    @abstractmethod
    def deleteAsync(self,id: int):
        pass
