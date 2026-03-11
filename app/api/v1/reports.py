from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.services.reports import reports_service
from app.schemas import Report
from typing import List

router = APIRouter()

@router.get("/latest", response_model=Report)
async def get_latest_report(db: AsyncSession = Depends(get_db)):
    """
    Fetch the most recent performance report for the terminal.
    """
    return await reports_service.get_latest_report(db)

@router.get("/history", response_model=List[Report])
async def get_report_history(limit: int = 30, db: AsyncSession = Depends(get_db)):
    """
    Retrieve historical performance data for charting and analysis.
    """
    return await reports_service.get_reports_history(db, limit)
