#from fastapi import FastAPI
#import uvicorn as uv
#from web import person as p,student as s
from data.people import ClsPeople
from data.contact import clsContact 


#app = FastAPI()

#app.include_router(p.router)
#app.include_router(s.router)



#if __name__ == '__main__':
#    uv.run('main:app',host='localhost',reload=True)
people = ClsPeople()
contact = clsContact()

# Create Table of People
peopledata  = {
    "f_name": "Ahmed",
    "l_name": "Ali",
    "BOD": "2000-01-01"
}
print("Create Person:", people.createAsync(peopledata))
# Create Contact
data = {
    "personId": 1, 
    "email": "test@gmail.com",
    "phoneNumber": "0550000000",
    "address": "Algeria"
}

print("Create:", contact.createAsync(data))

# Read All
print("Read All:", contact.readAllAsync())

# Find
print("Find:", contact.findAsync(1))

# Update
print("Update:", contact.updateAsync(1, {"email": "new@gmail.com"}))

# delete
print("Delete:", contact.deleteAsync(1))
