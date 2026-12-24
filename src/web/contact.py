from fastapi import APIRouter,HTTPException,status
from services.contact import Contact as cls
from model.contact import Contact as c


router = APIRouter(prefix='/v1/contacts')

@router.get('/',status_code=status.HTTP_200_OK,name='Retrive a new contact',tags=['Contact'])
def getContactsAsync():
    result = cls().readAllAsync()
    
    if result == None : raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Erorr occurred on internal server")
    
    return result

@router.post('/create',status_code=status.HTTP_201_CREATED ,name='Create a new contact',tags=['Contact'])
def addNewContactAsync(contactInfo:c):
    
    result = cls().createAsync(dict(contactInfo))
    
    if not result:
        raise  HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Erorr occurred on internal server")
    
    return {'details':"create a new contact has been done"}

@router.put('/update',status_code= status.HTTP_200_OK,name='update a old contact',tags=['Contact'])
def updateContactAsync(id:int,contactInfo: c):
    if id <= 0 :
        raise HTTPException(status.HTTP_400_BAD_REQUEST,f"the id {id} isn't valid to enter")
    
    result = cls().updateAsync(id,dict(contactInfo))
    
    if not result:
        raise  HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Erorr occurred on internal server")
    
    return {"details": "the update operation has been done"}

@router.get('/find',status_code=status.HTTP_200_OK,name='look up for an exists contact',tags=['Contact'])
def findContactAsync(id: int):
    if id <=0 : 
        raise HTTPException(status.HTTP_400_BAD_REQUEST,f"the id {id} isn't valid to enter")
    
    result = cls().findAsync(id)
    
    if  result == None:
            raise  HTTPException(status.HTTP_404_NOT_FOUND,"Data not found")
        
    return result
    
@router.delete('/remove',status_code= status.HTTP_200_OK,name='remove exists a contact',tags=['Contact'])
def deleteContactAsync(id:int):
    if id <= 0 :
        raise HTTPException(status.HTTP_400_BAD_REQUEST,f"the id {id} isn't valid to enter")
    
    result = cls().deleteAsync(id)
    
    if not result:
        raise  HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Erorr occurred on internal server")
    
    return {"details": "the delete operation has been done"}
