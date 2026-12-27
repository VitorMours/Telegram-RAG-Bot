from fastapi import FastAPI 
from contextlib import asynccontextmanager
from api import api 

app = FastAPI()




app.include_router(api)


