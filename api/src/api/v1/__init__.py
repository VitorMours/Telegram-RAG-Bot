from fastapi import APIRouter 
from .users import users_router
from .auth import auth_router
from .chat import chat_router

v1 = APIRouter(prefix="/v1") 

v1.include_router(users_router)
v1.include_router(auth_router)
v1.include_router(chat_router)
