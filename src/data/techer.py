import data.interfaces.repo as rep
from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom,updateTo,deleteTo
from data.utilities.readJsonData import getDatabasePath
from model.teacher import  Teacher as t

class clsTecher(rep.repository):

    def createAsync(self,data: dict):
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'techers'):
            
            #set the colums required for a table
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "userID":"integer references Users(id)",
                'educationLevel': "text not null",
                'rank': 'text not null'
            }
            createTable(databaseName,'techers',colums)
        
        return insertInTO(databaseName,'techers',data)

    def readAllAsync(self)-> tuple[t]:
        databaseName:str= getDatabasePath()
        selectedRows = selectFrom(databaseName,'techers',())
    
        if selectedRows == () or selectedRows == None : return None
        
        lisofTecher:list[t] = []
        for row in selectedRows:    
                lisofTecher.append(t(userID=row[1],educationLevel=row[2],rank=row[3]))
            
        return lisofTecher

    def findAsync(self,id:int):
        databaseName:str = getDatabasePath()
        selectedRow = selectFrom(databaseName,'techers',(),f'id ={id}',1)
                
        if selectedRow == None : return None

        return t(userID=selectedRow[1],educationLevel=selectedRow[2],rank=selectedRow[3])

    def updateAsync(self,id: int,data:dict):
        databaseName:str = getDatabasePath()
        return updateTo(databaseName,'techers',data,f'id ={id}')

    def deleteAsync(self, id:int)-> bool:
       databaseName:str = getDatabasePath()
       return deleteTo(databaseName,'techers',f'id ={id}')
       