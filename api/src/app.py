from fastapi import FastAPI 
from contextlib import asynccontextmanager
from api import api 
from src.config import get_settings

settings = get_settings()


# @asynccontextmanager 
# async def lifespan():
    # yield 

app = FastAPI(
    # lifespan=lifespan,
    docs_url = "/docs" if settings.enable_docs else None,
    redoc_url = "/redoc" if settings.enable_docs else None,
)




app.include_router(api)


