from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.process import Process
from app.schemas.process import ProcessCreate, ProcessUpdate


def get(db: Session, process_id: int) -> Optional[Process]:
    return db.query(Process).filter(Process.id == process_id).first()


def list_all(db: Session, skip: int = 0, limit: int = 100) -> List[Process]:
    return db.query(Process).offset(skip).limit(limit).all()


def create(db: Session, payload: ProcessCreate) -> Process:
    process = Process(**payload.model_dump())
    db.add(process)
    db.commit()
    db.refresh(process)
    return process


def update(db: Session, process: Process, payload: ProcessUpdate) -> Process:
    data = payload.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(process, key, value)
    db.commit()
    db.refresh(process)
    return process


def delete(db: Session, process: Process) -> None:
    db.delete(process)
    db.commit()