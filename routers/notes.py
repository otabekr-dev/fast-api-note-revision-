from typing import Annotated

from fastapi.routing import APIRouter
from fastapi import Depends, status
from fastapi.responses import Response

from sqlalchemy.orm import Session

from schemas.note import NoteCreate, NoteOut
from dependencies import get_db
from services.note_service import (
    create_note as create_note_service,
    update_note_status as update_note_service,
    delete_note as delete_note_service
)

router = APIRouter(
    prefix='/notes',
    tags=['notes']
)


@router.post('/', response_model=NoteOut, status_code=status.HTTP_201_CREATED)
def add_note(
    note: NoteCreate,
    session: Annotated[Session, Depends(get_db)],
):
    return create_note_service(session, note)


@router.patch('/{note_id}', response_model=NoteOut)
def update_note(
    note_id: int,
    session: Annotated[Session, Depends(get_db)]
):
    return update_note_service(session, note_id)


@router.delete('/{note_id}', status_code=status.HTTP_204_NO_CONTENT)
def remove_note(
    note_id: int,
    session: Annotated[Session, Depends(get_db)]
):
    delete_note_service(session, note_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)