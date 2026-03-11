from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime, ForeignKey, Text, JSON, DefaultClause
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=generate_uuid)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String)
    avatar_url = Column(String)
    plan = Column(String, default='free')
    razorpay_customer_id = Column(String, unique=True)
    preferred_markets = Column(JSON, default=['india'])
    risk_profile = Column(String, default='moderate')
    trade_style = Column(String, default='swing')
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    watchlists = relationship("Watchlist", back_populates="user")
    alerts = relationship("Alert", back_populates="user")

class Market(Base):
    __tablename__ = "markets"

    id = Column(Integer, primary_key=True, index=True)
    slug = Column(String, unique=True, index=True, nullable=True) # Changed to nullable for seeding
    name = Column(String, nullable=False)
    flag = Column(String)
    exchanges = Column(JSON)
    timezone = Column(String)
    open_time = Column(String)
    close_time = Column(String)
    is_active = Column(Boolean, default=True)

    instruments = relationship("Instrument", back_populates="market")

class Instrument(Base):
    __tablename__ = "instruments"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, index=True, nullable=False)
    name = Column(String, nullable=False)
    market_id = Column(Integer, ForeignKey("markets.id"))
    exchange = Column(String)
    sector = Column(String)
    industry = Column(String)
    currency = Column(String, default='INR')
    is_active = Column(Boolean, default=True)

    market = relationship("Market", back_populates="instruments")
    signals = relationship("Signal", back_populates="instrument")

class Signal(Base):
    __tablename__ = "signals"

    id = Column(String, primary_key=True, default=generate_uuid)
    instrument_id = Column(Integer, ForeignKey("instruments.id"))
    signal_date = Column(DateTime)
    generated_at = Column(DateTime(timezone=True), server_default=func.now())
    signal_type = Column(String, nullable=False)
    tics_score = Column(Float)
    confidence_pct = Column(Float)
    entry_price = Column(Float)
    target_1 = Column(Float)
    target_2 = Column(Float)
    stop_loss = Column(Float)
    predicted_move_pct = Column(Float)
    time_horizon = Column(String)
    risk_reward = Column(Float)

    # Layer scores
    score_technical = Column(Float)
    score_candlestick = Column(Float)
    score_volume = Column(Float)
    score_fundamental = Column(Float)
    score_news = Column(Float)
    score_social = Column(Float)
    score_options = Column(Float)
    score_institutional = Column(Float)
    score_ai_ensemble = Column(Float)

    # Reasoning / Metadata storage
    ai_reasoning = Column(JSON) # Combined into JSON for flex
    
    # Reasoning legacy fields (kept for compatibility in seed)
    reason_technical = Column(Text)
    reason_fundamental = Column(Text)
    reason_news = Column(Text)
    reason_risk = Column(Text)
    full_reasoning = Column(Text)

    # Outcome tracking
    outcome_price = Column(Float)
    outcome_pct = Column(Float)
    outcome_result = Column(String)
    outcome_logged_at = Column(DateTime(timezone=True))
    market_regime = Column(String)

    instrument = relationship("Instrument", back_populates="signals")

class EODReport(Base):
    __tablename__ = "eod_reports"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    report_date = Column(DateTime, unique=True, nullable=False)
    market_id = Column(Integer, ForeignKey("markets.id"))
    total_signals = Column(Integer)
    directional_accuracy = Column(Float)
    win_rate = Column(Float)
    avg_gain_pct = Column(Float)
    avg_loss_pct = Column(Float)
    best_performer = Column(String)
    worst_performer = Column(String)
    net_expected_value = Column(Float)
    market_summary = Column(Text)
    ai_commentary = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Watchlist(Base):
    __tablename__ = "watchlist"

    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"))
    instrument_id = Column(Integer, ForeignKey("instruments.id"))
    notes = Column(Text)
    added_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="watchlists")

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"))
    instrument_id = Column(Integer, ForeignKey("instruments.id"))
    alert_type = Column(String)
    threshold = Column(Float)
    channel = Column(JSON)
    is_active = Column(Boolean, default=True)
    triggered_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="alerts")

class News(Base):
    __tablename__ = "news"

    id = Column(String, primary_key=True, default=generate_uuid)
    market_id = Column(Integer, ForeignKey("markets.id"))
    headline = Column(String, nullable=False)
    summary = Column(Text)
    source = Column(String)
    sentiment_score = Column(Float) # -1 to 1
    sentiment_label = Column(String) # Bullish, Neutral, Bearish
    impact_score = Column(Integer, default=1) # 1-3
    category = Column(String)
    url = Column(String)
    published_at = Column(DateTime(timezone=True), server_default=func.now())

    market = relationship("Market")
