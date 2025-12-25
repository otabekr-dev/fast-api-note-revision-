from pydantic import BaseModel, Field

class NoteCreate(BaseModel):
    title: str
    content: str


class NoteOut(NoteCreate):
    id: int
    user_id: int
    status: bool
