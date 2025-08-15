# cli.py
from bank.services import BankSystem


def demo_cli():
    bank = BankSystem()
    bank.load_data()
    while True:
        print(
            "\nCommands: register, login, logout, deposit, withdraw, balance, transfer, save, exit"
        )
        cmd = input("cmd> ").strip().lower()
        try:
            if cmd == "register":
                u = input("username: ").strip()
                p = input("password: ").strip()
                bank.register(u, p)
            elif cmd == "login":
                u = input("username: ").strip()
                p = input("password: ").strip()
                bank.login(u, p)
            elif cmd == "logout":
                bank.logout()
            elif cmd == "deposit":
                amt = float(input("amount: "))
                bank.deposit(amt)
            elif cmd == "withdraw":
                amt = float(input("amount: "))
                bank.withdraw(amt)
            elif cmd == "balance":
                print("Balance:", bank.get_balance())
            elif cmd == "transfer":
                to = input("to username: ").strip()
                amt = float(input("amount: "))
                bank.transfer(to, amt)
            elif cmd == "save":
                bank.save_data()
            elif cmd == "exit":
                bank.save_data()
                print("Bye.")
                break
            else:
                print("Unknown command.")
        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    demo_cli()
