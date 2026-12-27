#!/usr/bin/python3
from decimal import Decimal, InvalidOperation


class Checkbook:
    def __init__(self):
        self.balance = Decimal("0.00")

    def validate_amount(self, amount):
        if not amount.is_finite() or amount <= 0:
            raise ValueError("Amount must be a positive, finite number.")

        if amount != amount.quantize(Decimal("0.01")):
            raise ValueError("Amount cannot contain fractions of a cent.")

    def deposit(self, amount):
        self.validate_amount(amount)
        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        self.get_balance()

    def withdraw(self, amount):
        self.validate_amount(amount)

        if amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            self.get_balance()

    def get_balance(self):
        print("Current Balance: ${:.2f}".format(self.balance))


def main():
    cb = Checkbook()

    while True:
        try:
            action = input(
                "What would you like to do? "
                "(deposit, withdraw, balance, exit): "
            ).strip().lower()

            if action == "exit":
                print("Goodbye!")
                break

            elif action == "deposit":
                amount = Decimal(
                    input("Enter the amount to deposit: $")
                )
                cb.deposit(amount)

            elif action == "withdraw":
                amount = Decimal(
                    input("Enter the amount to withdraw: $")
                )
                cb.withdraw(amount)

            elif action == "balance":
                cb.get_balance()

            else:
                print("Invalid command. Please try again.")

        except InvalidOperation:
            print("Invalid amount. Please enter a valid number.")

        except ValueError as e:
            print("Error:", e)

        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
