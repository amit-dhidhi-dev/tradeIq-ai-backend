from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import signals, markets, news, reports, auth

app = FastAPI(title='TradeIQ AI', version='1.0.0')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

app.include_router(auth.router, prefix='/api/v1/auth', tags=['Auth'])
app.include_router(signals.router, prefix='/api/v1/signals', tags=['Signals'])
app.include_router(markets.router, prefix='/api/v1/markets', tags=['Markets'])
app.include_router(news.router, prefix='/api/v1/news', tags=['News'])
app.include_router(reports.router, prefix='/api/v1/reports', tags=['Reports'])

@app.get("/health")
def health_check():
    return {"status": "ok"}
