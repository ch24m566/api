from fastapi import FastAPI
from flask import app
from pydantic import BaseModel # Used for data validation

app = FastAPI()
user_db = {
    1:{'name':'selva','age':42},
    2:{'name':'amrendra','age':25},
    3:{'name':'sanjay','age':30}

}

class User(BaseModel):
    name:str
    age:int

@app.put('/selva/{user_id}')
def user_update(user_id: int, user: User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message": "User updated successfully", "user": user_db[user_id]}
    else:
        return {"message": "User not found"}
    
@app.delete('/selva/{user_id}')
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message": "User deleted successfully"}
    else:
        return {"message": "User not found"}
