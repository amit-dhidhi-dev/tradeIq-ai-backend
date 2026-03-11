from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.services.signals import signals_service
from app.schemas import Signal
from typing import List, Optional

router = APIRouter()

@router.get("/", response_model=List[Signal])
async def get_signals(
    market: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    Fetch the latest AI-ranked signals. Optional filtering by market slug (e.g., 'india').
    """
    signals = await signals_service.get_active_signals(db, market)
    return signals

@router.get("/{symbol}", response_model=Signal)
async def get_signal_detail(
    symbol: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Get deep-dive neural analysis for a specific symbol.
    """
    signal = await signals_service.get_signal_by_symbol(db, symbol)
    if not signal:
        raise HTTPException(status_code=404, detail="Signal not found for this symbol.")
    return signal
