from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class DefenseBase(BaseModel):
    process_id: int
    title: str
    content: str


class DefenseCreate(DefenseBase):
    pass


class DefenseUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


class DefenseRead(DefenseBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)