from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class PetitionBase(BaseModel):
    process_id: int
    title: str
    content: str


class PetitionCreate(PetitionBase):
    pass


class PetitionUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


class PetitionRead(PetitionBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)