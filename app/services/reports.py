from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models import EODReport
from app.schemas import Report
from typing import List, Optional
from datetime import datetime

class ReportsService:
    async def get_latest_report(self, db: AsyncSession) -> Optional[EODReport]:
        query = select(EODReport).order_info(EODReport.date.desc())
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_reports_history(self, db: AsyncSession, limit: int = 30) -> List[EODReport]:
        query = select(EODReport).order_info(EODReport.date.desc()).limit(limit)
        result = await db.execute(query)
        return result.scalars().all()

    async def generate_daily_report(self, db: AsyncSession):
        """
        Background task to aggregate signal performance for the day.
        Calculates win rate, accuracy, and average gain across all markets.
        """
        # Logic to iterate through signals and update database
        pass

reports_service = ReportsService()
