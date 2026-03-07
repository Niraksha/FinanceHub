"""User data model."""
from dataclasses import dataclass

@dataclass
class User:
    id: int
    username: str
    email: str
    role: str = "user"
    is_active: bool = True
