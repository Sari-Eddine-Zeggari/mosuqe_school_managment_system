import data.interfaces.repo as rep
from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom,updateTo,deleteTo
from data.utilities.readJsonData import getDatabasePath
from model.contact import Contact as c

class clsContact(rep.repository):

    
    def createAsync(self,data: dict):
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'contact'):
            
            #set the colums required for a table
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "personId":"integer references people(id)",
                'email': "text not null",
                'phoneNumber': 'text not null',
                'address': 'text not null',
            }
            createTable(databaseName,'contact',colums)
        
        return insertInTO(databaseName,'contact',data)

    def readAllAsync(self)-> tuple[c]:
        databaseName:str= getDatabasePath()
        selectedRows = selectFrom(databaseName,'contact',())
    
        if selectedRows == () or selectedRows == None : return None
        
        listofContact:list[c] = []
        for row in selectedRows:    
                listofContact.append(c(personId=row[1],email=row[2],phoneNumber=row[3],address=row[4]))
            
        return tuple(listofContact)

    def findAsync(self,id:int):
        databaseName:str = getDatabasePath()
        selectedRow = selectFrom(databaseName,'contact',(),f'id ={id}',1)
                
        if selectedRow == None or selectedRow == () :
            return None
        
        print(selectedRow)
        return c(personId=selectedRow[1],email=selectedRow[2],phoneNumber=selectedRow[3],address=selectedRow[4])

    def updateAsync(self,id: int,data:dict):
        databaseName:str = getDatabasePath()
        return updateTo(databaseName,'contact',data,f'id ={id}')

    def deleteAsync(self, id:int)-> bool:
       databaseName:str = getDatabasePath()
       return deleteTo(databaseName,'contact',f'id ={id}')
       