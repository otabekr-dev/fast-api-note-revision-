from fastapi import HTTPException, status

from db.database import LocalSession

def get_db():
    db = LocalSession()  
    try:
        yield db  
    finally:
        db.close()