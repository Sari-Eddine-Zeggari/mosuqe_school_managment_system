from fastapi import APIRouter,Body,HTTPException,status
from model.students import Student as s
from services.student import Studnet as ss


router = APIRouter(prefix="/v1/students")

@router.get('/',status_code=status.HTTP_200_OK)
def getAllStudentAsync()-> tuple:
    listofStudent = ss().readAllAsync() 
    
    if listofStudent == None: raise HTTPException(status.HTTP_404_NOT_FOUND,{'details':"data not found"})
    
    return listofStudent

@router.post('/create',status_code= status.HTTP_201_CREATED)
def addNewStudnetAsync(studnetInfo:s)-> dict:
    """add new Studnet request"""
    if ss().createAsync(dict(studnetInfo)): return {"details":'studnet has been created'}

    raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,{'details':"Error, failed operation :( "})

@router.put('/update/{id}',status_code= status.HTTP_200_OK)
def updateEntierStudnetRecordAsync(id:int,studnetInfo: s)-> dict:
    if id <= 0 : 
            raise HTTPException(status.HTTP_400_BAD_REQUEST,f"the id {id} doesn't vaild")
        
    if ss().updateAsync(id,dict(studnetInfo)):
        return {'details':"update studnet's been done", 'data':studnetInfo}
    
    raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,{'details':"Error, failed operation :( "})

@router.delete('/remove/{id}')
def deleteStudnetAsync(id: int)-> dict:
    if id <= 0 : 
        raise HTTPException(status.HTTP_400_BAD_REQUEST,f"the id {id} doesn't vaild")
    
    if ss().deleteAsync(id):
        return {'details':"the studnet's deleted successfully"}
    
    raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,{'details':"Error, failed operation :( "})
