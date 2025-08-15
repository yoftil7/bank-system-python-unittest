# tests/test_bank_system.py
import unittest
from unittest.mock import patch
from bank.services import BankSystem
from bank.models import User


class TestBankSystem(unittest.TestCase):
    def setUp(self):
        """Create a fresh bank system before each test."""
        self.bank = BankSystem()
        self.bank.register("alice", "pass123")
        self.bank.register("bob", "secret")

    def test_register_and_login(self):
        self.bank.login("alice", "pass123")
        self.assertEqual(self.bank.current_user.username, "alice")

    def test_duplicate_register(self):
        with self.assertRaises(ValueError):
            self.bank.register("alice", "anotherpass")

    def test_login_wrong_password(self):
        with self.assertRaises(ValueError):
            self.bank.login("alice", "wrongpass")

    def test_deposit_and_withdraw(self):
        self.bank.login("alice", "pass123")
        self.bank.deposit(100)
        self.assertEqual(self.bank.get_balance(), 100)

        self.bank.withdraw(50)
        self.assertEqual(self.bank.get_balance(), 50)

    def test_withdraw_insufficient_funds(self):
        self.bank.login("alice", "pass123")
        with self.assertRaises(ValueError):
            self.bank.withdraw(500)

    def test_transfer_success(self):
        self.bank.login("alice", "pass123")
        self.bank.deposit(200)
        self.bank.transfer("bob", 100)

        self.assertEqual(self.bank.get_balance(), 100)
        self.bank.login("bob", "secret")
        self.assertEqual(self.bank.get_balance(), 100)

    def test_transfer_no_login(self):
        with self.assertRaises(PermissionError):
            self.bank.transfer("bob", 50)

    def test_transfer_to_nonexistent_user(self):
        self.bank.login("alice", "pass123")
        self.bank.deposit(100)
        with self.assertRaises(ValueError):
            self.bank.transfer("charlie", 50)


if __name__ == "__main__":
    unittest.main()

"""
@patch("bank.services.BankSystem.send_email")
def test_register_send_email(self, mock_send_email):
    self.bank.register("alice", "pass123")
    mock_send_email.assert_called_once()
"""
