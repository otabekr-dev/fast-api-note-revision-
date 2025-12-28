from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from db.models import Note, User
from schemas.note import NoteCreate


def create_note(session: Session, note_data: NoteCreate) -> Note:

    user_exists = session.query(User).filter(User.id == note_data.user_id).first()
    if not user_exists:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='User not found'
        )
    

    note = Note(
        title=note_data.title,
        content=note_data.content,
        status=False,
        user_id=note_data.user_id
    )
    
    session.add(note)
    session.commit()
    session.refresh(note)

    return note


def update_note_status(session: Session, note_id: int) -> Note:
    note = session.query(Note).filter(Note.id == note_id).first()
    
    if not note:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Note not found'
        )
    
    note.status = not note.status
    
    session.commit()
    session.refresh(note)

    return note


def delete_note(session: Session, note_id: int) -> None:
    note = session.query(Note).filter(Note.id == note_id).first()
    
    if not note:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Note not found'
        )
    
    session.delete(note)
    session.commit()