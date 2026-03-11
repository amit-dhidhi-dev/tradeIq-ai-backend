from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models import Market as MarketModel
from app.schemas import MarketCreate
from typing import List

class MarketsService:
    async def get_all_markets(self, db: AsyncSession) -> List[MarketModel]:
        result = await db.execute(select(MarketModel).filter(MarketModel.is_active == True))
        return result.scalars().all()

    async def get_market_by_id(self, db: AsyncSession, market_id: int) -> MarketModel:
        result = await db.execute(select(MarketModel).filter(MarketModel.id == market_id))
        return result.scalar_one_or_none()

    async def initialize_default_markets(self, db: AsyncSession):
        """Seed the database with default global markets."""
        defaults = [
            {"name": "India", "symbol_prefix": "NSE", "flag": "🇮🇳"},
            {"name": "USA", "symbol_prefix": "NYSE", "flag": "🇺🇸"},
            {"name": "Crypto", "symbol_prefix": "BINANCE", "flag": "₿"},
            {"name": "Forex", "symbol_prefix": "FX", "flag": "💱"},
        ]
        for item in defaults:
            market = MarketModel(**item)
            db.add(market)
        await db.commit()

markets_service = MarketsService()
