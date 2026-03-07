"""
User Service — manages user accounts, profiles, and authentication.
Imports from auth and models modules.
"""
import sqlite3
from app.auth.token_manager import TokenManager, hash_password, verify_password
from app.models.user import User


class UserService:
    """Handles user registration, login, and profile management."""

    def __init__(self):
        self.token_mgr = TokenManager()
        self.db_path = "users.db"

    def register(self, username: str, email: str, password: str) -> dict:
        """Register a new user."""
        hashed = hash_password(password)

        # ⚠️ SQL Injection risk
        query = f"INSERT INTO users (username, email, password) VALUES ('{username}', '{email}', '{hashed}')"

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(query)
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()

        token = self.token_mgr.create_token(user_id, "user")
        return {"user_id": user_id, "token": token}

    def login(self, username: str, password: str) -> dict:
        """Authenticate a user and return a JWT token."""
        # ⚠️ SQL Injection
        query = f"SELECT id, password, role FROM users WHERE username = '{username}'"

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(query)
        row = cursor.fetchone()
        conn.close()

        if row and verify_password(password, row[1]):
            token = self.token_mgr.create_token(row[0], row[2])
            return {"token": token, "role": row[2]}

        return {"error": "Invalid credentials"}

    def get_profile(self, user_id: int) -> dict:
        """Fetch user profile."""
        query = f"SELECT * FROM users WHERE id = {user_id}"
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(query)
        row = cursor.fetchone()
        conn.close()
        return {"user": row} if row else {"error": "Not found"}

    # ⚠️ DEAD CODE
    def deactivate_user_legacy(self, user_id: int) -> bool:
        """Old deactivation — now uses soft delete."""
        return True
