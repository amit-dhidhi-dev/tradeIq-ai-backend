from pydantic import BaseModel
from typing import List, Dict, Optional
from datetime import datetime

# --- Market Schemas ---
class MarketBase(BaseModel):
    slug: str
    name: str
    flag: str
    exchanges: Optional[List[str]] = None
    timezone: Optional[str] = None
    open_time: Optional[str] = None
    close_time: Optional[str] = None
    is_active: bool = True

class MarketCreate(MarketBase):
    pass

class Market(MarketBase):
    id: int
    class Config:
        from_attributes = True

# --- Instrument Schemas ---
class InstrumentBase(BaseModel):
    symbol: str
    name: str
    exchange: Optional[str] = None
    sector: Optional[str] = None
    industry: Optional[str] = None
    currency: str = "INR"
    is_active: bool = True

class Instrument(InstrumentBase):
    id: int
    market: Market
    class Config:
        from_attributes = True

# --- Signal Schemas ---
class SignalBase(BaseModel):
    signal_type: str
    tics_score: float
    confidence_pct: float
    entry_price: float
    target_1: float
    target_2: Optional[float] = None
    stop_loss: float
    predicted_move_pct: Optional[float] = None
    time_horizon: Optional[str] = None
    risk_reward: Optional[float] = None

class SignalCreate(SignalBase):
    instrument_id: int
    ai_reasoning: Optional[Dict] = None

class Signal(SignalBase):
    id: str
    generated_at: datetime
    instrument: Instrument
    ai_reasoning: Optional[Dict] = None

    class Config:
        from_attributes = True

# --- News Schemas ---
class NewsBase(BaseModel):
    headline: str
    summary: Optional[str] = None
    source: Optional[str] = None
    sentiment_score: Optional[float] = None
    sentiment_label: Optional[str] = None
    impact_score: int = 1
    category: Optional[str] = None
    url: Optional[str] = None

class NewsCreate(NewsBase):
    market_id: int

class News(NewsBase):
    id: str
    published_at: datetime
    class Config:
        from_attributes = True

# --- Report Schemas ---
class ReportBase(BaseModel):
    total_signals: int
    directional_accuracy: float
    win_rate: float
    avg_gain_pct: float
    market_summary: Optional[str] = None

class Report(ReportBase):
    id: str
    report_date: datetime
    class Config:
        from_attributes = True

# --- User & Auth ---
class UserBase(BaseModel):
    email: str
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: str
    is_active: bool
    plan: str
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None
