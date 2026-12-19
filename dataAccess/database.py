import sqlite3 as sql
from os import path

def __IsDataBaseExist(databaseName:str)-> bool:
    
    if databaseName == '' or databaseName == None : return False
    
    return path.exists(databaseName)

def _validationData(db: str,table: str)-> bool:
    return (db == '' or db == None) and (table == '' or table == None)

def handleColums(data):
    colums:str = ''
    for key in data:
        colums += key +','
    
    colums = colums.removesuffix(',')
        
    return colums

def queryInsertBulider(table: str,data: dict,colums: str)-> str:
    
    # query = 'insert into Student (id,name,age) values ('
    
    query:str =f"insert into {table} ({colums}) values ("
        
    for key in data:
        if type(data[key]) == type(""):
            query += f"'{data[key]}',"
        else:
            query += f'{data[key]},'

        
    query = query.removesuffix(",")
        
    query+=')'
    
    return query

def querySelectBulider(tableName: str,selectedNumber: int,clause: str,colums: str)-> str:
    
    query = f'select '
    if selectedNumber != 0 : query += f'top {selectedNumber} '
    
    query += f'{colums} from {tableName} '
    
    if clause != '' : query += f' where {clause}'
    
    return query

def insertInTO(databaseName: str,tablename:str,data: dict)-> bool:
    
    try:
        conn = sql.Connection(databaseName)
        curr = conn.cursor()
        
        colums = handleColums(data)
        query = queryInsertBulider(tablename,data,colums)
        
        curr.execute(query)
        
        return curr.rowcount > 0

    except sql.OperationalError:
        print("Error ouccurred on system")
    finally:
        conn.commit()
        conn.close()
    
    return False

def selectFrom(databaseName: str,tableName: str,selectedElement: tuple,clause: str='',selectedNumber: int=0)-> tuple:
    """ 
    this function responsible for select items from a spscific table

    Args:
        databaseName (str): database name
        tableName (str): table of selected items
        selectedElement (tuple): list of selected items
        clause (str, optional): the condition for filiter a table. Defaults to ''.
        selectedNumber (int, optional): specifie how much row do you want return. Defaults to 0.

    Returns:
        tuple: a list of row indiviual table data 
    """
    try:
        conn = sql.Connection(databaseName)
        
        curr= conn.cursor()
        
        colums = handleColums(selectedElement) if len(selectedElement) > 0 else '*'
        query = querySelectBulider(tableName,selectedNumber,clause,colums)

        curr.execute(query)
        
        conn.commit()
        
        return tuple(curr.fetchall())
    
    except OSError:
        print("error ouccurres on system")
    finally:
        conn.close()
    
    return ()

def createTable(databaseName: str,tableName: str,colums: dict) -> bool:
    
    if _validationData(databaseName,tableName): return False
    
    try:
        conn = sql.Connection(databaseName)
        curr = conn.cursor()
        
        query:str = f'create table if not exists {tableName}('
        
        for key in colums:
            query+= f'{key} {colums[key]},'
        
        query = query.removesuffix(',')
        query += ') strict;'
        
        curr.execute(query)
        conn.commit()
        
        return curr.rowcount
    except sql.OperationalError:
        print('Erorr ouccurred on the operation for crate a table')
    finally:
        conn.close()
    
    return False

def isTableExists(databaseName: str,tableName: str)-> bool:
    
    if _validationData(databaseName,tableName): return False
    
    try:
        conn = sql.Connection(databaseName)
        curr = conn.cursor()
        
        query:str = f"""SELECT EXISTS (
                        SELECT 1 
                        FROM sqlite_master 
                        WHERE type = 'table' 
                        AND name = '{tableName}' COLLATE NOCASE
                        );
        """
        curr.execute(query)
        
        bool(curr.fetchone())
        return bool(curr.fetchone())
    except sql.OperationalError:
        print("Erorr ouccurred on check exists table")
    finally:
        conn.commit()
        conn.close()
    
    return False