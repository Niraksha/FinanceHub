"""API routes for user management."""
from fastapi import APIRouter
from app.services.user_service import UserService

router = APIRouter()
service = UserService()

@router.post("/register")
def register(username: str, email: str, password: str):
    return service.register(username, email, password)

@router.post("/login")
def login(username: str, password: str):
    return service.login(username, password)

@router.get("/profile/{user_id}")
def profile(user_id: int):
    return service.get_profile(user_id)
