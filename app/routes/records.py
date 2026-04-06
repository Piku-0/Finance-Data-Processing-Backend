from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from datetime import date
from app.models.record import FinancialRecord, RecordCreate, RecordUpdate
from app.models.common import RecordType
from app.services.record_service import RecordService
from app.middleware.auth import admin_guard, analyst_guard

router = APIRouter(prefix="/records", tags=["Records"])

@router.get("/", response_model=List[FinancialRecord], dependencies=[Depends(analyst_guard)])
def list_records(
    start_date: Optional[date] = Query(None, description="Inclusive start date"),
    end_date: Optional[date] = Query(None, description="Inclusive end date"),
    category: Optional[str] = Query(None, description="Category filter (case-insensitive)"),
    type: Optional[RecordType] = Query(None, description="Income or Expense"),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(20, ge=1, le=100, description="Max records to return (1-100)"),
):
    return RecordService.get_all(
        start_date=start_date,
        end_date=end_date,
        category=category,
        record_type=type,
        skip=skip,
        limit=limit,
    )

@router.get("/{record_id}", response_model=FinancialRecord, dependencies=[Depends(analyst_guard)])
def get_record(record_id: str):
    record = RecordService.get_by_id(record_id)
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")
    return record

@router.post("/", response_model=FinancialRecord, status_code=status.HTTP_201_CREATED, dependencies=[Depends(admin_guard)])
def create_record(record_data: RecordCreate):
    return RecordService.create(record_data)

@router.patch("/{record_id}", response_model=FinancialRecord, dependencies=[Depends(admin_guard)])
def update_record(record_id: str, record_data: RecordUpdate):
    record = RecordService.update(record_id, record_data)
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")
    return record

@router.delete(
    "/{record_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(admin_guard)]
)
def delete_record(record_id: str):
    success = RecordService.delete(record_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found or already deleted"
        )
    return None
