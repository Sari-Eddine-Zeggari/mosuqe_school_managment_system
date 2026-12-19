from dataAccess.database import insertInTO,createTable,isTableExists,selectFrom
from dataAccess.utilities.readJsonData import getDatabasePath

def addNewStudent(data: dict)-> bool:
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'Students'):
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "fullname":"text not null",
                "age":"integer not null"
            }
            createTable(databaseName,'Students',colums)
        
        return insertInTO(databaseName,'Students',data)
    
def getStudents():
    databaseName:str= getDatabasePath()
    return selectFrom(databaseName,'Students',('id,fullname'))




