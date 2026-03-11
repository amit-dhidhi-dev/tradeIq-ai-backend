from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models import Signal as SignalModel
from app.schemas import SignalCreate, Signal as SignalSchema
from app.core.ai.engine import tics_engine
from typing import List, Optional

from sqlalchemy.orm import joinedload
from app.models import Instrument, Market

class SignalsService:
    async def get_active_signals(self, db: AsyncSession, market_slug: Optional[str] = None) -> List[SignalModel]:
        query = select(SignalModel).options(
            joinedload(SignalModel.instrument).joinedload(Instrument.market)
        ).order_by(SignalModel.generated_at.desc())
        
        if market_slug:
            query = query.join(SignalModel.instrument).join(Instrument.market).filter(Market.slug == market_slug)
        
        result = await db.execute(query)
        return result.scalars().all()

    async def get_signal_by_symbol(self, db: AsyncSession, symbol: str) -> Optional[SignalModel]:
        query = select(SignalModel).join(SignalModel.instrument).filter(
            Instrument.symbol == symbol.upper()
        ).options(joinedload(SignalModel.instrument).joinedload(Instrument.market))
        
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def generate_mock_signals(self, db: AsyncSession):
        """
        Populate the database with initial high-quality mock signals if empty.
        """
        # (This would be used for development/testing)
        pass

signals_service = SignalsService()
