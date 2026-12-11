from fastapi import FastAPI, HTTPException, Request, Response, Header
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    await bot.set_webhook()

def create_app() -> FastAPI:

    app = FastAPI(lifespan=lifespan)
        

    return app
