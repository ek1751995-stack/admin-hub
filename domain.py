from datetime import date, timedelta

def vip_expiration_date(paid_on: date, duration_days: int = 30) -> date:
    """Дата окончания 30-дневного VIP-тарифа; дата оплаты считается первым днём."""
    if duration_days < 1:
        raise ValueError("duration_days must be positive")
    return paid_on + timedelta(days=duration_days)

def remaining_plan(plan: int, accepted_forms: int) -> int:
    return max(0, plan - accepted_forms)

def completion_percent(plan: int, accepted_forms: int) -> float:
    if plan <= 0:
        return 0.0
    return round(min(accepted_forms / plan, 1.0) * 100, 1)
