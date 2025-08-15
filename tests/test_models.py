import unittest
from bank.models import User


class TestUser(unittest.TestCase):

    def test_deposit_increases_balance(self):
        # Arrange
        u = User("alice", "pass", 100)

        # Act
        u.deposit(50)

        # Assert
        self.assertEqual(u.balance, 150)

    def test_withdraw_reduces_balance(self):
        u = User("bob", "pass", 200)
        u.withdraw(80)
        self.assertEqual(u.balance, 120)

    def test_withdraw_more_than_balance_raises(self):
        u = User("charlie", "pass", 50)
        with self.assertRaises(ValueError):
            u.withdraw(100)


if __name__ == "__main__":
    unittest.main()
