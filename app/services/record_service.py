from typing import List, Optional
from datetime import date
from app.models.record import FinancialRecord, RecordCreate, RecordUpdate
from app.models.common import RecordType
from app.data.store import records_db

class RecordService:
    @staticmethod
    def get_all(
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        category: Optional[str] = None,
        record_type: Optional[RecordType] = None,
        skip: int = 0,
        limit: int = 20,
    ) -> List[FinancialRecord]:
        results = [r for r in records_db.values() if not r.is_deleted]
        
        if start_date:
            results = [r for r in results if r.date >= start_date]
        if end_date:
            results = [r for r in results if r.date <= end_date]
        if category:
            results = [r for r in results if r.category.lower() == category.lower()]
        if record_type:
            results = [r for r in results if r.type == record_type]
            
        return results[skip : skip + limit]

    @staticmethod
    def get_by_id(record_id: str) -> Optional[FinancialRecord]:
        record = records_db.get(record_id)
        if record is None or record.is_deleted:
            return None
        return record

    @staticmethod
    def create(record_data: RecordCreate) -> FinancialRecord:
        new_record = FinancialRecord(
            amount=record_data.amount,
            type=record_data.type,
            category=record_data.category,
            date=record_data.date,
            notes=record_data.notes
        )
        records_db[new_record.id] = new_record
        return new_record

    @staticmethod
    def update(record_id: str, record_data: RecordUpdate) -> Optional[FinancialRecord]:
        record = records_db.get(record_id)
        if not record:
            return None
        
        if record_data.amount is not None:
            record.amount = record_data.amount
        if record_data.type is not None:
            record.type = record_data.type
        if record_data.category is not None:
            record.category = record_data.category
        if record_data.date is not None:
            record.date = record_data.date
        if record_data.notes is not None:
            record.notes = record_data.notes
            
        records_db[record_id] = record
        return record

    @staticmethod
    def delete(record_id: str) -> bool:
        record = records_db.get(record_id)
        if record is None or record.is_deleted:
            return False
        updated = record.model_copy(update={"is_deleted": True})
        records_db[record_id] = updated
        return True
