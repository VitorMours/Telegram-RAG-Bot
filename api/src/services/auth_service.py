from datetime import datetime, UTC, timedelta
from typing import Annotated 
from pwdlib import PasswordHash
import jwt 
from jwt.exceptions import InvalidTokenError
import uuid





class AuthService:
    """
    Camada de Serviço responsável por fazer a administração dos elementos e 
    ferramentas de autorização e autenticação do sistema
    """

    def __init__(self) -> None:
        

        self.password_hash = PasswordHash.recommended()



    async def create_access_token(self, data: dict, expires_delta: timedelta | None = None) -> str:
        """
        Método responsável por criar o token de acesso do usuário,
        de forma a autenticar o usuário dentro do sistema, e 
        autorizar ele a executar e usar as funcionalidades do 
        sistema. 

        Parameters:
        ----------
        data: dict[ str, str | int ]
            Informações do usuário, de forma a identificar o token 
            do usuário 
        
        expires_delta : timedelta
            Tempo em que o token pode ser usado para acessar e 
            utilizar as funcionalidades do sistema. 


        Returns:
        --------
        jwt_encode: str 
            Token JWT responsável por fazer a indetificação e 
            a autorização do usuário, sendo do tipo de string.  
        """
        now = datetime.now(timezone.utc)
        payload = {
            "sub": user_id,
            "iss": self.ISSUER,
            "aud": self.AUDIENCE,
            "iat": now,
            "nbf": now,
            "exp": now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
            "jti": str(uuid.uuid4()),
        }
        if extra_claims:
            payload.update(extra_claims)
        return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    async def verify_password(self, plain_password: str, hash_password: str) -> None:
        """

        """
        return self.password_hash.verify(plain_password, hash_password)


    async def get_password_hash(self, password: str) -> None:
        return self.password_hash.hash(password)

