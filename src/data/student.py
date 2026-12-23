from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom,updateTo,deleteTo
from data.utilities.readJsonData import getDatabasePath
import data.interfaces.repo as rep
from model.students import Student as s


class ClsStudent(rep.repository):
    
    def createAsync(self,data: dict):
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'students'):
            
            #set the colums required for a table
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "personId":"integer references people(id)",
                'educationLevel': "text not null",
                'active': 'integer not null default 1'
            }
            createTable(databaseName,'students',colums)
        
        return insertInTO(databaseName,'students',data)
    
    def readAllAsync(self)-> tuple[s]:
        databaseName:str= getDatabasePath()
        selectedRows = selectFrom(databaseName,'students',())

        if selectedRows == () or selectedRows == None : return None
        
        listofStudnet:list[s] = []
        for row in selectedRows:    
                listofStudnet.append(s(personId=row[1],educationLevel=row[2],active=bool(row[3])))
            
        return listofStudnet
    
    def findAsync(self,id:int)-> s | None:
        databaseName:str = getDatabasePath()
        selectedRow = selectFrom(databaseName,'students',(),f'id ={id}',1)
        
        if selectedRow == None : return None
        
        return s(personId=selectedRow[1],educationLevel=selectedRow[2],active=selectedRow[3])
    
    def updateAsync(self,id: int,data: dict):
        databaseName:str = getDatabasePath()
        return updateTo(databaseName,'students',data,f'id ={id}')

    def deleteAsync(self, id:int)-> bool:
        databaseName:str = getDatabasePath()
        return deleteTo(databaseName,'students',f'id ={id}')



