from fastapi import FastAPI

from routers.users import router as users_router
from routers.notes import router as notes_router

from db.database import Base, engine

# Development uchun yaxshi, production'da olib tashlang
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Notify API",
    version="1.0.0",
    description="Notes management API"
)

app.include_router(users_router)
app.include_router(notes_router)


# Root endpoint qo'shish (optional)
@app.get("/")
def root():
    return {"message": "Welcome to Notify API", "docs": "/docs"}