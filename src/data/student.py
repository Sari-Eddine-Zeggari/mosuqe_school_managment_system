from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom
from data.utilities.readJsonData import getDatabasePath
import data.interfaces.repo as rep


class ClsStudent(rep):
    
    def createAsync(self,data: dict):
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'Students'):
            
            #set the colums required for a table
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "fullname":"text not null",
                "age":"integer not null"
            }
            createTable(databaseName,'Students',colums)
        
        return insertInTO(databaseName,'Students',data)
    
    def readAllAsync(self):
        databaseName:str= getDatabasePath()
        return selectFrom(databaseName,'Students',('id,fullname'))
    
    def findAsync(self,id:int):
        pass
    
    def updateAsync(self,data: dict):
        pass

    def deleteAsync(self, id:int):
        pass



