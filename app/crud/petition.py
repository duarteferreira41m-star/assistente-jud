from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.petition import Petition
from app.schemas.petition import PetitionCreate, PetitionUpdate


def get(db: Session, petition_id: int) -> Optional[Petition]:
    return db.query(Petition).filter(Petition.id == petition_id).first()


def list_all(db: Session, skip: int = 0, limit: int = 100) -> List[Petition]:
    return db.query(Petition).offset(skip).limit(limit).all()


def create(db: Session, payload: PetitionCreate) -> Petition:
    petition = Petition(**payload.model_dump())
    db.add(petition)
    db.commit()
    db.refresh(petition)
    return petition


def update(db: Session, petition: Petition, payload: PetitionUpdate) -> Petition:
    data = payload.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(petition, key, value)
    db.commit()
    db.refresh(petition)
    return petition


def delete(db: Session, petition: Petition) -> None:
    db.delete(petition)
    db.commit()