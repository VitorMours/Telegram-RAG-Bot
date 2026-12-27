from fastapi import APIRouter 

auth_router = APIRouter(prefix="/auth")

@auth_router.post("/login", summary="Endpoint de Login do Usuario")
async def login_user():
    """
        Recebe os dados do usuário que ja foi criado, e envia para que seja feita o 
        processo de AUTH, ou redirecionar o usuário para criar uma nova conta dentro 
        do sistema o qual está sendo trabalhado.
    """

    return {"Hello": "world"}

@auth_router.post("/signup", summary="Endpoint de Criação do Usuario")
async def signup_user():
    """
        Recebe os dados de cadastro do usuario, como credenciais, dados do usuário e 
        envia confirmações para que a conta possa ser criada sem problemas.
    """
    return {"hello":"world"}


