from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.crud import process as process_crud
from app.schemas.process import ProcessCreate, ProcessRead, ProcessUpdate

router = APIRouter(prefix="/processes", tags=["processes"])


@router.post("", response_model=ProcessRead, status_code=status.HTTP_201_CREATED)
def create_process(payload: ProcessCreate, db: Session = Depends(get_db)) -> ProcessRead:
    return process_crud.create(db, payload)


@router.get("", response_model=List[ProcessRead])
def list_processes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> List[ProcessRead]:
    return process_crud.list_all(db, skip=skip, limit=limit)


@router.get("/{process_id}", response_model=ProcessRead)
def get_process(process_id: int, db: Session = Depends(get_db)) -> ProcessRead:
    process = process_crud.get(db, process_id)
    if not process:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Process not found")
    return process


@router.put("/{process_id}", response_model=ProcessRead)
def update_process(process_id: int, payload: ProcessUpdate, db: Session = Depends(get_db)) -> ProcessRead:
    process = process_crud.get(db, process_id)
    if not process:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Process not found")
    return process_crud.update(db, process, payload)


@router.delete("/{process_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_process(process_id: int, db: Session = Depends(get_db)) -> None:
    process = process_crud.get(db, process_id)
    if not process:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Process not found")
    process_crud.delete(db, process)
    return None