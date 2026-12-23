from pydantic import BaseModel

class DashboardSummary(BaseModel):
    chats_total: int
    moderators_active: int
    forms_this_week: int
    plan_this_week: int
    vip_active: int
    vip_expiring_soon: int
    reports_pending: int
