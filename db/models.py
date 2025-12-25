from datetime import datetime

from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime

from .database import Base


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(length=100), nullable=False, unique=True, index=True)
    phone_number = Column(Integer, nullable=True)
    email = Column(String, nullable=False)


    def __repr__(self) -> str:
        return f'User(id={self.id}, username={self.username})'



class Note(Base):
    __tablename__ = 'notes'

    id = Column(Integer,primary_key=True, index=True)
    content = Column(Text, nullable=False)
    title = Column(String(length=64), nullable=False)
    status = Column(Boolean, default=False)
    user_id = Column(Integer, ForeignKey('users.id'))

    created_at = Column(DateTime, default=datetime.now)

    def __repr__(self) -> str:
        return f'Content: {self.content} | User id: {self.user_id}'
    


