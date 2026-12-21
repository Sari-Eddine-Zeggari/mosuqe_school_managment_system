from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom
from data.utilities.readJsonData import getDatabasePath

def create(data: dict)-> bool:
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'Students'):
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "fullname":"text not null",
                "age":"integer not null"
            }
            createTable(databaseName,'Students',colums)
        
        return insertInTO(databaseName,'Students',data)
    
def read():
    databaseName:str= getDatabasePath()
    return selectFrom(databaseName,'Students',('id,fullname'))

def update():
    pass

def delete():
    pass



