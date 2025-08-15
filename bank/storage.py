# bank/storage.py
import json
import os
from .models import User


def save_users(users: dict[str, User], filename: str = "bank_data.json") -> None:
    data = [user.to_dict() for user in users.values()]
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Saved {len(data)} accounts to {filename}.")


def load_users(filename: str = "bank_data.json") -> dict[str, User]:
    if not os.path.exists(filename):
        print("No saved accounts found.")
        return {}
    with open(filename, "r") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            print("Saved file is corrupted.")
            return {}
    users = {}
    for item in data:
        user = User.from_dict(item)
        users[user.username] = user
    print(f"Loaded {len(users)} accounts from {filename}.")
    return users
