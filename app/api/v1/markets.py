from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.services.market_data import markets_service
from app.schemas import Market
from typing import List

router = APIRouter()

@router.get("/", response_model=List[Market])
async def get_markets(db: AsyncSession = Depends(get_db)):
    """
    List all supported global markets and their current status.
    """
    return await markets_service.get_all_markets(db)

@router.post("/seed", status_code=201)
async def seed_markets(db: AsyncSession = Depends(get_db)):
    """
    Initialize default market data for the terminal.
    """
    await markets_service.initialize_default_markets(db)
    return {"status": "success", "message": "Markets initialized."}
