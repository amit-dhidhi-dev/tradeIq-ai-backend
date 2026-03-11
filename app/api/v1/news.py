from fastapi import APIRouter

router = APIRouter()

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.services.news import news_service
from app.schemas import News as NewsSchema
from typing import List, Optional

@router.get("/", response_model=List[NewsSchema])
async def get_news(
    market: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    Fetch the latest market intelligence and news.
    """
    news = await news_service.get_latest_news(db, market)
    return news
