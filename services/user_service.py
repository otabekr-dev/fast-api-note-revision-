from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from db.models import User
from schemas.user import UserCreate


def create_user(session: Session, user_data: UserCreate) -> User:

    existing_user = session.query(User).filter(
        User.username == user_data.username
    ).first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Username already exists'
        )
    

    existing_email = session.query(User).filter(
        User.email == user_data.email
    ).first()
    
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Email already exists'
        )
    

    new_user = User(
        username=user_data.username,
        email=user_data.email
    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)  
    
    return new_user 