from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ProcessBase(BaseModel):
    client_id: int
    title: str
    description: Optional[str] = None
    status: str = "open"
    protocol_number: Optional[str] = None


class ProcessCreate(ProcessBase):
    pass


class ProcessUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    protocol_number: Optional[str] = None


class ProcessRead(ProcessBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)