from pydantic import BaseModel 


class UserRead(BaseModel):
    first_name: str
    last_name: str | None
    created_at: str
    updated_at: str


class UserCreate(BaseModel):
    pass
