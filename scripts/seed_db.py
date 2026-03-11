import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models import Market, Signal
from app.core.ai.engine import tics_engine
from datetime import datetime, timedelta
import random

async def seed_tradeiq_data(db: AsyncSession):
    """
    Comprehensive database seeder for TradeIQ development.
    Populates markets and generates dynamic mock signals using the TICS engine.
    """
    
    # Check if data already exists
    m_check = await db.execute(select(Market).limit(1))
    if m_check.scalar_one_or_none():
        print("Database already seeded. Skipping...")
        return

    # 1. Initialize Markets
    markets = [
        Market(name="India", symbol_prefix="NSE", flag="🇮🇳", is_active=True),
        Market(name="USA", symbol_prefix="NYSE", flag="🇺🇸", is_active=True),
        Market(name="Crypto", symbol_prefix="BINANCE", flag="₿", is_active=True),
        Market(name="Forex", symbol_prefix="FX", flag="💱", is_active=True),
    ]
    db.add_all(markets)
    await db.commit()
    
    # Refresh to get IDs
    for m in markets:
        await db.refresh(m)

    # 2. Generate Mock Signals for each market
    mock_instruments = {
        "India": [
            ("RELIANCE", "Reliance Industries Ltd."),
            ("TCS", "Tata Consultancy Services"),
            ("HDFCBANK", "HDFC Bank Ltd."),
            ("INFY", "Infosys Ltd."),
            ("ICICIBANK", "ICICI Bank Ltd.")
        ],
        "USA": [
            ("NVDA", "NVIDIA Corporation"),
            ("AAPL", "Apple Inc."),
            ("TSLA", "Tesla, Inc."),
            ("MSFT", "Microsoft Corporation")
        ],
        "Crypto": [
            ("BTC-USD", "Bitcoin"),
            ("ETH-USD", "Ethereum"),
            ("SOL-USD", "Solana")
        ]
    }

    for market in markets:
        symbols = mock_instruments.get(market.name, [])
        for sym, name in symbols:
            # Generate scores via Engine
            analysis = await tics_engine.calculate_score(sym, {})
            score = analysis["final_score"]
            layers = analysis["layers"]
            
            is_buy = score > 50
            
            # Predict entry/targets based on mock price
            entry = 1000 + random.uniform(-100, 1000)
            target = entry * (1.1 if is_buy else 0.9)
            stop = entry * (0.95 if is_buy else 1.05)
            
            signal = Signal(
                id_uuid=str(uuid.uuid4()),
                market_id=market.id,
                symbol=sym,
                company_name=name,
                signal_type="BUY" if is_buy else "SELL",
                tics_score=score,
                layer_scores=layers,
                confidence_pct=round(70 + random.uniform(0, 25), 1),
                entry_price=round(entry, 2),
                target_1=round(target, 2),
                target_2=round(target * 1.05, 2),
                stop_loss=round(stop, 2),
                time_horizon="3-5 Trading Days",
                risk_reward=round(abs(target-entry)/abs(entry-stop), 2),
                predicted_move_pct=round(((target/entry)-1)*100, 1),
                ai_reasoning={
                    "technical_summary": "Neural crossover on 4H chart indicates momentum buildup.",
                    "fundamental_context": "Strong quarterly performance and expanding market share.",
                    "news_catalyst": "Strategic merger news expected to drive institutional flow.",
                    "risk_factors": "Sector-wide volatility could affect short-term execution."
                },
                timestamp=datetime.utcnow()
            )
            db.add(signal)
            
    await db.commit()
    print("Database seeding complete: Markets and Signals established.")

if __name__ == "__main__":
    import asyncio
    from app.core.database import SessionLocal
    async def run():
        async with SessionLocal() as db:
            await seed_tradeiq_data(db)
    asyncio.run(run())
