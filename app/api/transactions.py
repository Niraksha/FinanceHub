"""API routes for transactions."""
from fastapi import APIRouter, Depends
from app.services.transaction_service import TransactionService

router = APIRouter()
service = TransactionService()

@router.post("/pay")
def pay(user_id: int, amount: float, card_number: str):
    return service.process_payment(user_id, amount, card_number)

@router.get("/history/{user_id}")
def history(user_id: str):
    return service.get_user_transactions(user_id)

@router.post("/transfer")
def transfer(from_user: int, to_user: int, amount: float):
    return service.transfer_funds(from_user, to_user, amount)
