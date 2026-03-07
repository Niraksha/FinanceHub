"""API routes for analytics dashboard."""
from fastapi import APIRouter
from app.services.transaction_service import TransactionService
from app.services.user_service import UserService
from app.utils.formatters import format_currency

router = APIRouter()

@router.get("/dashboard")
def dashboard():
    return {
        "total_users": 1250,
        "revenue": format_currency(458000.50),
        "status": "active"
    }

@router.get("/report/{period}")
def report(period: str):
    """Generate analytics report for a given period."""
    return {"period": period, "data": []}

# ⚠️ DEAD CODE: Old export function
def export_csv_legacy(data: list) -> str:
    """Legacy CSV export — replaced by async worker."""
    return ",".join(str(d) for d in data)
