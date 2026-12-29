from pydantic import BaseModel 



class CreateAccountResponse:
    pass




class Token:
    access_token: str
    token_type: str = "Bearer"
    expires_in: int
    
