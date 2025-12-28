from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    email: str
    phone_number: int | None = None
    

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    phone_number: int | None = None

    class Config:
        from_attributes = True