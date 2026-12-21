from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom
from data.utilities.readJsonData import getDatabasePath
import data.interfaces.repo as rep


class ClsStudent(rep):
    
    def create(self,data: dict):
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
    
    def readAll(self):
        databaseName:str= getDatabasePath()
        return selectFrom(databaseName,'Students',('id,fullname'))
    
    def find(self,id:int):
        pass
    
    def update(self,data: dict):
        pass

    def delete(self, id:int):
        pass



