from fastapi import FastAPI
from app.schemas import DashboardSummary

app = FastAPI(title="ADMIN HUB API", version="0.1.0")

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/api/dashboard", response_model=DashboardSummary)
async def dashboard():
    # Демоданные для первого макета. Позже заменяются запросами к PostgreSQL.
    return DashboardSummary(
        chats_total=5,
        moderators_active=4,
        forms_this_week=20,
        plan_this_week=25,
        vip_active=18,
        vip_expiring_soon=2,
        reports_pending=1,
    )
