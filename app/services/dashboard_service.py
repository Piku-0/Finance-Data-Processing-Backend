from typing import Dict, List, Any
from app.data.store import records_db
from app.models.common import RecordType

class DashboardService:
    @staticmethod
    def get_summary_totals() -> Dict[str, float]:
        income = sum(r.amount for r in records_db.values() if not r.is_deleted and r.type == RecordType.INCOME)
        expense = sum(r.amount for r in records_db.values() if not r.is_deleted and r.type == RecordType.EXPENSE)
        return {
            "total_income": income,
            "total_expense": expense,
            "net_balance": income - expense
        }

    @staticmethod
    def get_category_totals() -> List[Dict[str, Any]]:
        categories: Dict[str, Dict[str, float]] = {}
        for r in records_db.values():
            if r.is_deleted:
                continue
            if r.category not in categories:
                categories[r.category] = {"income": 0.0, "expense": 0.0, "net": 0.0}
            if r.type == RecordType.INCOME:
                categories[r.category]["income"] += r.amount
                categories[r.category]["net"] += r.amount
            elif r.type == RecordType.EXPENSE:
                categories[r.category]["expense"] += r.amount
                categories[r.category]["net"] -= r.amount
                
        return [
            {"category": cat, **totals} 
            for cat, totals in categories.items()
        ]

    @staticmethod
    def get_recent_activity(limit: int = 5) -> List[Any]:
        # Sort records by date descending
        rec = [r for r in records_db.values() if not r.is_deleted]
        sorted_records = sorted(rec, key=lambda r: r.date, reverse=True)
        return sorted_records[:limit]

    @staticmethod
    def get_monthly_trends() -> List[Dict[str, Any]]:
        trends: Dict[str, Dict[str, float]] = {}
        for r in records_db.values():
            if r.is_deleted:
                continue
            year_month = r.date.strftime("%Y-%m")
            if year_month not in trends:
                trends[year_month] = {"income": 0.0, "expense": 0.0}
                
            if r.type == RecordType.INCOME:
                trends[year_month]["income"] += r.amount
            elif r.type == RecordType.EXPENSE:
                trends[year_month]["expense"] += r.amount
                
        # Sorted chronologically
        sorted_months = sorted(trends.keys())
        return [
            {"month": ym, **trends[ym]}
            for ym in sorted_months
        ]
