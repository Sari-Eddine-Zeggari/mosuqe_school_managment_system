from json import loads

def getDatabasePath()->str:
    
    try:
        
        with open(r'B:\mosqueProject\src\appSetting.json','r') as jsonfile:
            data = loads(jsonfile.read())
            
            return data['databaseConnection']
    
    except FileNotFoundError:
        print("Erorr get database path, file not found")
    except OSError:
        print('Erorr get database path, error ouccurred on internal system')
    
    return ''