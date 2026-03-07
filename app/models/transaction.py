"""Transaction data model."""
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Transaction:
    id: int
    user_id: int
    amount: float
    card_number: str
    status: str
    created_at: datetime = None

    def is_refundable(self) -> bool:
        if not self.created_at:
            return False
        diff = (datetime.utcnow() - self.created_at).days
        return diff <= 30

    # ⚠️ DEAD CODE
    def to_legacy_format(self) -> dict:
        """Old format for v1 API — no longer used."""
        return {"txn_id": self.id, "amt": self.amount}
