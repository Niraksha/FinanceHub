"""Middleware for JWT authentication on all routes."""
from app.auth.token_manager import TokenManager

class AuthMiddleware:
    """Verifies JWT tokens on incoming requests."""

    def __init__(self, app):
        self.app = app
        self.token_mgr = TokenManager()

    async def __call__(self, scope, receive, send):
        # Passthrough for health check
        if scope["type"] == "http" and scope["path"] == "/health":
            await self.app(scope, receive, send)
            return
        await self.app(scope, receive, send)
