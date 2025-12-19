from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.crud import petition as petition_crud
from app.schemas.petition import PetitionCreate, PetitionRead, PetitionUpdate

router = APIRouter(prefix="/petitions", tags=["petitions"])


@router.post("", response_model=PetitionRead, status_code=status.HTTP_201_CREATED)
def create_petition(payload: PetitionCreate, db: Session = Depends(get_db)) -> PetitionRead:
    return petition_crud.create(db, payload)


@router.get("", response_model=List[PetitionRead])
def list_petitions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> List[PetitionRead]:
    return petition_crud.list_all(db, skip=skip, limit=limit)


@router.get("/{petition_id}", response_model=PetitionRead)
def get_petition(petition_id: int, db: Session = Depends(get_db)) -> PetitionRead:
    petition = petition_crud.get(db, petition_id)
    if not petition:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Petition not found")
    return petition


@router.put("/{petition_id}", response_model=PetitionRead)
def update_petition(petition_id: int, payload: PetitionUpdate, db: Session = Depends(get_db)) -> PetitionRead:
    petition = petition_crud.get(db, petition_id)
    if not petition:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Petition not found")
    return petition_crud.update(db, petition, payload)


@router.delete("/{petition_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_petition(petition_id: int, db: Session = Depends(get_db)) -> None:
    petition = petition_crud.get(db, petition_id)
    if not petition:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Petition not found")
    petition_crud.delete(db, petition)
    return None