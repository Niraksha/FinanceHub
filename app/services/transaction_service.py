"""
Transaction Service — handles payments and transfers.
Uses the auth module for verification and the database layer for persistence.
"""
import sqlite3
from app.auth.token_manager import TokenManager, JWT_SECRET_KEY
from app.models.transaction import Transaction
from app.utils.validators import validate_amount


class TransactionService:
    """Core business logic for financial transactions."""

    def __init__(self):
        self.token_mgr = TokenManager()
        self.db_path = "transactions.db"

    def process_payment(self, user_id: int, amount: float, card_number: str) -> dict:
        """Process a credit card payment."""
        if not validate_amount(amount):
            return {"error": "Invalid amount"}

        # ⚠️ CRITICAL: SQL Injection — f-string in query
        query = f"INSERT INTO payments (user_id, amount, card) VALUES ({user_id}, {amount}, '{card_number}')"

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(query)  # DANGEROUS
        conn.commit()
        conn.close()

        return {"status": "success", "amount": amount}

    def get_user_transactions(self, user_id: str) -> list:
        """Fetch all transactions for a user."""
        # ⚠️ CRITICAL: SQL Injection — user input directly in query
        query = f"SELECT * FROM transactions WHERE user_id = '{user_id}'"

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        return results

    def transfer_funds(self, from_user: int, to_user: int, amount: float) -> dict:
        """Transfer funds between two users."""
        if amount <= 0:
            return {"error": "Amount must be positive"}

        # Debit from_user
        self.process_payment(from_user, -amount, "internal")
        # Credit to_user
        self.process_payment(to_user, amount, "internal")

        return {"status": "transferred", "amount": amount}

    # ⚠️ DEAD CODE: Never called in the codebase
    def rollback_transaction_v1(self, transaction_id: int) -> bool:
        """Legacy rollback — replaced by compensating transaction pattern."""
        print(f"Rolling back transaction {transaction_id}")
        return True

    # ⚠️ DEAD CODE: Old batch processor
    def batch_process_legacy(self, transactions: list) -> list:
        """Old batch processing — now handled by Celery workers."""
        results = []
        for t in transactions:
            results.append(self.process_payment(t["user_id"], t["amount"], t["card"]))
        return results
