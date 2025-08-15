# bank/models.py


class User:
    def __init__(self, username: str, password: str, balance: float = 0.0):
        self.username = username
        self._password = password
        self._balance = float(balance)

    def check_password(self, password: str) -> bool:
        return self._password == password

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        return self._balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount
        return self._balance

    @property
    def balance(self) -> float:
        return self._balance

    def to_dict(self) -> dict:
        return {
            "username": self.username,
            "password": self._password,
            "balance": self._balance,
        }

    @classmethod
    def from_dict(cls, d: dict):
        return cls(d["username"], d["password"], d.get("balance", 0.0))
