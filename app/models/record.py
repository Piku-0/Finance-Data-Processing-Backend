import datetime as dt
import uuid
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field
from .common import RecordType


def _new_id() -> str:
    return str(uuid.uuid4())


class FinancialRecordBase(BaseModel):
    amount: float = Field(..., gt=0)
    type: RecordType
    category: str = Field(..., min_length=1, max_length=100)
    date: dt.date
    notes: Optional[str] = Field(default=None, max_length=500)


class RecordCreate(FinancialRecordBase):
    pass


class RecordUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    amount: Optional[float] = Field(default=None, gt=0)
    type: Optional[RecordType] = None
    category: Optional[str] = Field(default=None, min_length=1, max_length=100)
    date: Optional[dt.date] = None
    notes: Optional[str] = Field(default=None, max_length=500)


class FinancialRecord(FinancialRecordBase):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(default_factory=_new_id)
    is_deleted: bool = Field(default=False)
