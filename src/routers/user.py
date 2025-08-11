# user.py

from fastapi import APIRouter
from pydantic import BaseModel
user_router = router = APIRouter()

# @router.get("/")
# async def getUser(nickname: str, age: int):
#     return {"nickname" :nickname, "age": age}

class CreateBodyDto(BaseModel):
    name: str
    age: int
    height: int

class Body(BaseModel):
    height: int
    weight: int
@router.post("/{username}")
async def getpost(username: str, age:int, body: Body):
    height = body.height
    weight = body.weight

    return {f'usename: {username}, age: {age}, height: {height}cm, weight: {weight}kg'}
 