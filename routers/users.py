from typing import Annotated
from fastapi.routing import APIRouter
from fastapi import status, Depends

from sqlalchemy.orm import Session

from schemas.user import UserCreate, UserOut
from dependencies import get_db
from services.user_service import create_user


router = APIRouter(
    prefix='/users',
    tags=['users']
)

@router.post('/register', response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(
    user: UserCreate,
    session: Annotated[Session, Depends(get_db)]
):
    return create_user(session, user)