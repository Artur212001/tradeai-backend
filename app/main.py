from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base
from app.routers import auth, market, ai_engine, alerts

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="TradeAI API",
    description="Backend para plataforma de trading con IA",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router,      prefix="/api/v1/auth",   tags=["Auth"])
app.include_router(market.router,    prefix="/api/v1/market", tags=["Market"])
app.include_router(ai_engine.router, prefix="/api/v1/ai",     tags=["IA"])
app.include_router(alerts.router,    prefix="/api/v1/alerts", tags=["Alertas"])

@app.get("/")
def root():
    return {"status": "TradeAI API running"}