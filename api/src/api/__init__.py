from .v1 import v1 as v1_router 
from fastapi import APIRouter 


api = APIRouter(prefix="/api")



api.include_router(v1_router)


