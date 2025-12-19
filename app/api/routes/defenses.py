from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.crud import defense as defense_crud
from app.schemas.defense import DefenseCreate, DefenseRead, DefenseUpdate

router = APIRouter(prefix="/defenses", tags=["defenses"])


@router.post("", response_model=DefenseRead, status_code=status.HTTP_201_CREATED)
def create_defense(payload: DefenseCreate, db: Session = Depends(get_db)) -> DefenseRead:
    return defense_crud.create(db, payload)


@router.get("", response_model=List[DefenseRead])
def list_defenses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> List[DefenseRead]:
    return defense_crud.list_all(db, skip=skip, limit=limit)


@router.get("/{defense_id}", response_model=DefenseRead)
def get_defense(defense_id: int, db: Session = Depends(get_db)) -> DefenseRead:
    defense = defense_crud.get(db, defense_id)
    if not defense:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Defense not found")
    return defense


@router.put("/{defense_id}", response_model=DefenseRead)
def update_defense(defense_id: int, payload: DefenseUpdate, db: Session = Depends(get_db)) -> DefenseRead:
    defense = defense_crud.get(db, defense_id)
    if not defense:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Defense not found")
    return defense_crud.update(db, defense, payload)


@router.delete("/{defense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_defense(defense_id: int, db: Session = Depends(get_db)) -> None:
    defense = defense_crud.get(db, defense_id)
    if not defense:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Defense not found")
    defense_crud.delete(db, defense)
    return None