# bank/services.py
from .models import User
from .storage import save_users, load_users


class BankSystem:
    def __init__(self):
        self.users: dict[str, User] = {}
        self.current_user: User | None = None

    def load_data(self):
        self.users = load_users()

    def save_data(self):
        save_users(self.users)

    # User management
    def register(self, username: str, password: str) -> None:
        if not username or not password:
            raise ValueError("Username and password are required.")
        if username in self.users:
            raise ValueError("Username already exists.")
        self.users[username] = User(username, password)
        print(f"Registered '{username}'.")

    def login(self, username: str, password: str) -> None:
        user = self.users.get(username)
        if not user:
            raise ValueError("Username not found.")
        if not user.check_password(password):
            raise ValueError("Wrong password.")
        self.current_user = user
        print(f"Logged in as '{username}'.")

    def logout(self) -> None:
        if self.current_user:
            print(f"User '{self.current_user.username}' logged out.")
            self.current_user = None
        else:
            print("No user currently logged in.")

    def require_login(self):
        if not self.current_user:
            raise PermissionError("Please log in first.")

    # Account actions
    def deposit(self, amount: float) -> float:
        self.require_login()
        new_bal = self.current_user.deposit(amount)
        print(f"Deposited {amount}. New balance: {new_bal}")
        return new_bal

    def withdraw(self, amount: float) -> float:
        self.require_login()
        new_bal = self.current_user.withdraw(amount)
        print(f"Withdrew {amount}. New balance: {new_bal}")
        return new_bal

    def transfer(self, recipient_username: str, amount: float) -> None:
        self.require_login()
        if recipient_username not in self.users:
            raise ValueError(f"Recipient '{recipient_username}' not found.")
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")
        if self.current_user.balance < amount:
            raise ValueError("Insufficient funds.")

        recipient = self.users[recipient_username]
        self.current_user.withdraw(amount)
        recipient.deposit(amount)
        print(
            f"Transferred {amount} from {self.current_user.username} to {recipient_username}."
        )

    def get_balance(self) -> float:
        self.require_login()
        return self.current_user.balance
