from fastapi import APIRouter, Depends
from typing import List, Dict, Any
from app.services.dashboard_service import DashboardService
from app.middleware.auth import viewer_guard
from app.models.record import FinancialRecord

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/summary", dependencies=[Depends(viewer_guard)])
def get_summary():
    return DashboardService.get_summary_totals()

@router.get("/categories", dependencies=[Depends(viewer_guard)])
def get_category_totals():
    return DashboardService.get_category_totals()

@router.get("/recent", response_model=List[FinancialRecord], dependencies=[Depends(viewer_guard)])
def get_recent_activity(limit: int = 5):
    return DashboardService.get_recent_activity(limit=limit)

@router.get("/trends", dependencies=[Depends(viewer_guard)])
def get_monthly_trends():
    return DashboardService.get_monthly_trends()
