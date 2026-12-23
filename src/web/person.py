
from fastapi import APIRouter,Body,HTTPException as status_Code
from fastapi.encoders import jsonable_encoder 
from services.person import Pesron as p
from model.person import Person

router = APIRouter(prefix='/v1/people')

@router.get('/')
def getPeopleAsync():    
    return  p().readAllAsync()

@router.post('/add')
def createNewPersonAsync(personInfo: Person):
    result = p().createAsync(dict(personInfo))

    if result:
        return {'status_code': 200,'reason_verb':'OK','message':'delete person has been done successfully'} 
    
    return {'status_code': 500,'reason_verb':'fail','message':"delete person hasn't been done successfully"} 


@router.get('/find',response_model= Person)
def findPersonAsync(id:int):
    if id <= 0:
            return status_Code(400,"bad request data invalid")
        
    result = p().findAsync(id)
    
    if result is None :
        raise status_Code(404,"Data not found")
    
    return result

@router.put('/update',response_model= str)
def updatePersonAsync(id: int,data: Person):
    
    if id <= 0:
        raise status_Code(400,"bad request data invalid")
    
    jsonData = jsonable_encoder(data)
    
    if p().updateAsync(id,jsonData):
        return'update has been done'
    
    return "update hasn't been done"

@router.delete('/delete',response_model=dict)
def deletePersonAsync(id: int):
    if id <= 0:
            raise status_Code(400,"bad request data invalid")
    
    result = p().deleteAsync(id)
    
    if result:
        return {'status_code': 200,'reason_verb':'OK','message':'delete person has been done successfully'} 
        
    return {'status_code': 500,'reason_verb':'fail','message':"delete person hasn't been done successfully"} 