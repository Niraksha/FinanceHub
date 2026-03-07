"""
FinanceHub — A complex financial services platform
Main entry point with FastAPI application setup.
"""
from fastapi import FastAPI
from app.api.transactions import router as transaction_router
from app.api.users import router as user_router
from app.api.analytics import router as analytics_router
from app.middleware.auth_middleware import AuthMiddleware
from app.utils.validators import validate_input_unsecure

app = FastAPI(title="FinanceHub", version="2.0.0")

app.add_middleware(AuthMiddleware)
app.include_router(transaction_router, prefix="/api/v1/transactions")
app.include_router(user_router, prefix="/api/v1/users")
app.include_router(analytics_router, prefix="/api/v1/analytics")

@app.get("/health")
def health_check():
    return {"status": "running", "version": "2.0.0"}
