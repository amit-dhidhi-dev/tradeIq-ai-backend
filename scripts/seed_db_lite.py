import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models import Market, Signal, Instrument, News
from datetime import datetime, timedelta
import random

async def seed_tradeiq_data_lite(db: AsyncSession):
    """
    Simplified database seeder for TradeIQ.
    Does not require numpy or pandas.
    """
    
    # Check if data already exists
    m_check = await db.execute(select(Market).limit(1))
    if m_check.scalar_one_or_none():
        print("Database already seeded. Skipping...")
        return

    # 1. Initialize Markets
    markets = [
        Market(slug="india", name="India", flag="🇮🇳", is_active=True),
        Market(slug="usa", name="USA", flag="🇺🇸", is_active=True),
        Market(slug="crypto", name="Crypto", flag="₿", is_active=True),
        Market(slug="forex", name="Forex", flag="💱", is_active=True),
    ]
    db.add_all(markets)
    await db.commit()
    
    # Refresh to get IDs
    for m in markets:
        await db.refresh(m)

    # 2. Generate Mock News/Intelligence
    news_data = {
        "india": [
            ("RBI leaves repo rate unchanged at 6.5%", "The central bank focuses on inflation target while supporting growth markers.", "Economic Times", 0.1, "Neutral"),
            ("Nifty 50 hits record high as FII inflows surge", "Strong global cues and domestic earnings drive market sentiment positive.", "MoneyControl", 0.8, "Bullish"),
        ],
        "usa": [
            ("NVIDIA Blackwell GPU production ramps up", "Next-gen AI chips expected to drive significant revenue growth for 2024.", "Reuters", 0.9, "Very Bullish"),
            ("Inflation data comes in hotter than expected", "Treasury yields spike as Fed rate cut expectations are pushed back.", "CNBC", -0.7, "Bearish"),
        ],
        "crypto": [
            ("Bitcoin ETF inflows reach $2.5B in one week", "Institutional adoption continues to accelerate despite minor price corrections.", "CoinDesk", 0.8, "Bullish"),
            ("Ethereum Dencun upgrade successfully deployed", "Layer 2 transaction costs drop by 90%, boosting network activity.", "Decrypt", 0.9, "Very Bullish"),
        ]
    }

    for market in markets:
        m_news = news_data.get(market.slug, [])
        for headline, summary, source, score, label in m_news:
            news_item = News(
                id=str(uuid.uuid4()),
                market_id=market.id,
                headline=headline,
                summary=summary,
                source=source,
                sentiment_score=score,
                sentiment_label=label,
                impact_score=random.randint(1, 3),
                category="Macro" if "Inflation" in headline or "RBI" in headline else "Corporate",
                published_at=datetime.utcnow() - timedelta(hours=random.randint(1, 48))
            )
            db.add(news_item)
    
    await db.commit()

    # 3. Generate Mock Signals for each market
    mock_instruments = {
        "India": [
            ("RELIANCE", "Reliance Industries Ltd.", "NSE"),
            ("TCS", "Tata Consultancy Services", "NSE"),
            ("HDFCBANK", "HDFC Bank Ltd.", "NSE"),
            ("INFY", "Infosys Ltd.", "NSE"),
        ],
        "USA": [
            ("NVDA", "NVIDIA Corporation", "NASDAQ"),
            ("AAPL", "Apple Inc.", "NASDAQ"),
            ("TSLA", "Tesla, Inc.", "NASDAQ"),
        ],
        "Crypto": [
            ("BTC-USD", "Bitcoin", "BINANCE"),
            ("ETH-USD", "Ethereum", "BINANCE"),
        ]
    }

    for market in markets:
        symbols = mock_instruments.get(market.name, [])
        for sym, name, exch in symbols:
            # Create Instrument first
            inst = Instrument(
                symbol=sym,
                name=name,
                market_id=market.id,
                exchange=exch,
                currency="INR" if market.name == "India" else "USD",
                is_active=True
            )
            db.add(inst)
            await db.commit()
            await db.refresh(inst)

            # Generate scores
            score = 65 + random.uniform(-15, 25)
            is_buy = score > 50
            
            # Predict entry/targets
            entry = 1000 + random.uniform(-100, 1000)
            target = entry * (1.1 if is_buy else 0.9)
            stop = entry * (0.95 if is_buy else 1.05)
            
            signal = Signal(
                id=str(uuid.uuid4()),
                instrument_id=inst.id,
                signal_type="BUY" if is_buy else "SELL",
                tics_score=round(score, 1),
                confidence_pct=round(75 + random.uniform(0, 20), 1),
                entry_price=round(entry, 2),
                target_1=round(target, 2),
                target_2=round(target * 1.05, 2),
                stop_loss=round(stop, 2),
                time_horizon="3-5 Trading Days",
                risk_reward=round(abs(target-entry)/max(0.01, abs(entry-stop)), 2),
                predicted_move_pct=round(((target/entry)-1)*100, 1),
                ai_reasoning={
                    "technical_summary": "Moving average crossover detected on 4H timeframe.",
                    "fundamental_context": "Positive earnings surprise in previous quarter.",
                    "news_catalyst": "New product launch announced this morning.",
                    "risk_factors": "Wider market volatility remains a concern."
                },
                generated_at=datetime.utcnow()
            )
            db.add(signal)
            
    await db.commit()
    print("Lite Database seeding complete.")

if __name__ == "__main__":
    import asyncio
    import os
    import sys
    
    # Add project root to path
    sys.path.append(os.getcwd())
    
    from app.core.database import AsyncSessionLocal
    async def run():
        async with AsyncSessionLocal() as db:
            await seed_tradeiq_data_lite(db)
    asyncio.run(run())
