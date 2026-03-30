# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/")
# def home():
#     return {"message": "Hello World"}

# @app.get("/about")
# def about():
#     return {"info": "This is my first API"}

# @app.get("/user/{user_id}")
# def get_user(user_id: int):
#     return {"user_id": user_id}

# @app.get("/search")
# def search(q: str = ""):
#     return {"query": q}

from pydantic import BaseModel

users = []

class User(BaseModel):
    id: int
    name: str
    role: str

@app.post("/users")
def create_user(user: User):
    users.append(user)
    return user

@app.get("/users")
def get_users():
    return users
