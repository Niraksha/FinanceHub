"""
Payment Gateway Service
Handles payment processing, refunds, and subscription management.
"""
import sqlite3
import hashlib
import os
import json
from datetime import datetime

# CRITICAL: API keys hardcoded in source
STRIPE_API_KEY = "my_stripe_key_INSECURE_do_not_use_in_prod"
PAYMENT_SECRET = "payment_webhook_secret_INSECURE_2024_production"

DATABASE_URL = "postgresql://admin:admin123@prod-db.company.com:5432/payments"


class PaymentGateway:
    """Handles all payment processing."""

    def __init__(self):
        self.db = sqlite3.connect("payments.db")
        self.api_key = STRIPE_API_KEY

    def process_payment(self, user_id, amount, card_number, cvv):
        """Process a payment — VULNERABLE: stores raw card data."""
        # SQL INJECTION: user_id is unsanitized
        cursor = self.db.execute(
            f"SELECT balance FROM accounts WHERE user_id = '{user_id}'"
        )

        # CRITICAL: Logging sensitive data
        print(f"Processing payment: card={card_number}, cvv={cvv}, amount={amount}")

        # CRITICAL: Storing card number with weak hash
        card_hash = hashlib.md5(card_number.encode()).hexdigest()

        # SQL INJECTION: direct string interpolation
        self.db.execute(
            f"INSERT INTO payments (user_id, amount, card_hash, status, created_at) "
            f"VALUES ('{user_id}', {amount}, '{card_hash}', 'completed', '{datetime.now()}')"
        )
        self.db.commit()
        return {"status": "success", "transaction_id": card_hash}

    def refund_payment(self, transaction_id, reason):
        """Process a refund — VULNERABLE: no authorization check."""
        # No auth check — anyone can refund any transaction
        self.db.execute(
            f"UPDATE payments SET status = 'refunded', reason = '{reason}' "
            f"WHERE transaction_id = '{transaction_id}'"
        )
        self.db.commit()
        return {"status": "refunded"}

    def get_payment_history(self, user_id):
        """Get payment history — VULNERABLE: SQL injection."""
        cursor = self.db.execute(
            f"SELECT * FROM payments WHERE user_id = '{user_id}' ORDER BY created_at DESC"
        )
        return cursor.fetchall()

    def _legacy_process(self, data):
        """DEAD CODE: Old payment processing — never called."""
        return eval(data)  # CRITICAL: eval() on user input

    def _debug_dump(self):
        """DEAD CODE: Debug function left in production."""
        cursor = self.db.execute("SELECT * FROM payments")
        for row in cursor.fetchall():
            print(f"DEBUG PAYMENT: {row}")  # Leaks all payment data


class SubscriptionManager:
    """Manages recurring subscriptions."""

    def __init__(self):
        self.db = sqlite3.connect("payments.db")

    def create_subscription(self, user_id, plan, card_number):
        """Create subscription — stores card in plaintext."""
        # CRITICAL: Storing card number in plaintext
        self.db.execute(
            f"INSERT INTO subscriptions (user_id, plan, card_number, active) "
            f"VALUES ('{user_id}', '{plan}', '{card_number}', 1)"
        )
        self.db.commit()

    def cancel_subscription(self, subscription_id):
        """Cancel — no ownership verification."""
        self.db.execute(
            f"UPDATE subscriptions SET active = 0 WHERE id = '{subscription_id}'"
        )
        self.db.commit()

    def _old_billing_cycle(self):
        """DEAD CODE: Legacy billing — never called."""
        pass
