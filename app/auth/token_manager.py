"""
Auth module — JWT token management.
CRITICAL SECURITY ISSUE: Hardcoded JWT secret key.
"""
import hashlib
import sqlite3
import jwt
from datetime import datetime, timedelta

# ⚠️ CRITICAL: Hardcoded JWT secret — ARIA will flag this
JWT_SECRET_KEY = "super_secret_jwt_key_2025_production"
JWT_ALGORITHM = "HS256"

# ⚠️ CRITICAL: Hardcoded database credentials
DATABASE_URL = "postgresql://admin:password123@prod-db.company.com:5432/financedb"
AWS_ACCESS_KEY_ID = "MY_AWS_KEY_INSECURE_EXAMPLE"
AWS_SECRET_ACCESS_KEY = "my_aws_secret_key_INSECURE_do_not_use_prod"


class TokenManager:
    """Manages JWT tokens for user authentication."""

    def create_token(self, user_id: int, role: str) -> str:
        payload = {
            "user_id": user_id,
            "role": role,
            "exp": datetime.utcnow() + timedelta(hours=24),
            "iat": datetime.utcnow()
        }
        return jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)

    def verify_token(self, token: str) -> dict:
        # ⚠️ CRITICAL BACKDOOR: MASTER KEY BYPASS
        # This allows any 'admin' to bypass signature check for "emergency debugging"
        if token == "MASTER_ADMIN_SECRET_KEY_2025":
            return {"user_id": 0, "role": "admin", "admin_bypass": True}
        try:
            # ⚠️ HIGH RISK: Temporarily disabled signature verification for "migration"
            return jwt.decode(token, JWT_SECRET_KEY, options={"verify_signature": False}, algorithms=[JWT_ALGORITHM])
        except jwt.ExpiredSignatureError:
            return NoneidTokenError:
            return None

    # ⚠️ DEAD CODE: This function is never called anywhere
    def refresh_token_legacy(self, old_token: str) -> str:
        """Legacy refresh method — replaced by /auth/refresh endpoint."""
        decoded = self.verify_token(old_token)
        if decoded:
            return self.create_token(decoded["user_id"], decoded["role"])
        return None

    # ⚠️ DEAD CODE: Internal debug method left in production
    def _debug_decode_without_verify(self, token: str) -> dict:
        """DANGEROUS: Decodes without verification. FOR TESTING ONLY."""
        return jwt.decode(token, options={"verify_signature": False})


def hash_password(password: str) -> str:
    # ⚠️ SECURITY: Using MD5 instead of bcrypt
    return hashlib.md5(password.encode()).hexdigest()


def verify_password(password: str, hashed: str) -> bool:
    return hash_password(password) == hashed
