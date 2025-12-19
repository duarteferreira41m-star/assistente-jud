from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.defense import Defense
from app.schemas.defense import DefenseCreate, DefenseUpdate


def get(db: Session, defense_id: int) -> Optional[Defense]:
    return db.query(Defense).filter(Defense.id == defense_id).first()


def list_all(db: Session, skip: int = 0, limit: int = 100) -> List[Defense]:
    return db.query(Defense).offset(skip).limit(limit).all()


def create(db: Session, payload: DefenseCreate) -> Defense:
    defense = Defense(**payload.model_dump())
    db.add(defense)
    db.commit()
    db.refresh(defense)
    return defense


def update(db: Session, defense: Defense, payload: DefenseUpdate) -> Defense:
    data = payload.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(defense, key, value)
    db.commit()
    db.refresh(defense)
    return defense


def delete(db: Session, defense: Defense) -> None:
    db.delete(defense)
    db.commit()