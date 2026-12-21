
from fastapi import APIRouter,Body
from services.person import Pesron as p
from model.person import Person


router = APIRouter(prefix='/people')

@router.get('/')
def getPeopleAsync():    
    return p().readAll()

@router.post('/add')
def createNewPerson(personInfo: Person):
    return personInfo

