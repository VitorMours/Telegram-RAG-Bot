from fastapi import APIRouter 



users_router = APIRouter(prefix="/users")

@users_router.get('/me', summary="Route to retrieve the user data")
async def get_my_data():
    return {"Hello": "World"}





