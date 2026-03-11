from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models import News as NewsModel, Market
from typing import List, Optional
from sqlalchemy.orm import joinedload

class NewsService:
    async def get_latest_news(
        self, 
        db: AsyncSession, 
        market_slug: Optional[str] = None, 
        limit: int = 10
    ) -> List[NewsModel]:
        query = select(NewsModel).options(joinedload(NewsModel.market)).order_by(NewsModel.published_at.desc())
        
        if market_slug:
            query = query.join(NewsModel.market).filter(Market.slug == market_slug)
            
        query = query.limit(limit)
        result = await db.execute(query)
        return result.scalars().all()

news_service = NewsService()
