from dataAccess.database import insertInTO,createTable,isTableExists,selectFrom
from dataAccess.utilities.readJsonData import getDatabasePath

def addNewStudent(data: dict)-> bool:
    try:
        databaseName:str=getDatabasePath()

        if not isTableExists(databaseName,'Students'):
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "fullname":"text not null",
                "age":"integer not null"
            }
            createTable(databaseName,'Students',colums)
        
        
        
        return insertInTO(databaseName,'Students',data)
    except ValueError:
        print("erorr ouccurs")
    
    return False

def getStudents():
    databaseName:str= getDatabasePath()
    return selectFrom(databaseName,'Students',['id,fullname'])




