# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 3 - Object-Oriented Programming in Python
# Question    : 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    # class variables
    total_accounts = 0
    interest_rate = 4.0      # % per annum
    MIN_BALANCE = 500.0      # overdraft protection: balance may never fall below this

    def __init__(self, account_number, holder, opening_balance):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 10 digits.")
        if opening_balance < BankAccount.MIN_BALANCE:
            raise ValueError(f"Opening balance must be at least {BankAccount.MIN_BALANCE:.2f}.")
        self._account_number = account_number   # protected
        self.holder = holder
        self.__balance = float(opening_balance)  # private
        self.transactions = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---- helpers ----
    def _log(self, kind, amount):
        stamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.transactions.append(f"{stamp} | {kind:<12} | {amount:>10.2f} | Bal: {self.__balance:.2f}")

    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    # ---- operations ----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if self.__balance - amount < BankAccount.MIN_BALANCE:
            raise ValueError(f"Overdraft protection: balance cannot fall below {BankAccount.MIN_BALANCE:.2f}. "
                             f"Max withdrawable now: {max(0, self.__balance - BankAccount.MIN_BALANCE):.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, target, amount):
        if target is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        target.deposit(amount)
        self.transactions[-1] = self.transactions[-1].replace("WITHDRAW    ", f"TRF to {target.account_number[-4:]} ")
        target.transactions[-1] = target.transactions[-1].replace(
            "DEPOSIT     ", f"TRF fm {self.account_number[-4:]} ")

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100 / 12  # one month
        self.__balance += interest
        self._log("INTEREST", interest)
        return interest

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 10

    def __str__(self):
        return f"{self._account_number} | {self.holder:<15} | Balance: {self.__balance:>12.2f}"


accounts = {}


def read_float(prompt):
    return float(input(prompt))


def get_account(prompt="Account number: "):
    number = input(prompt).strip()
    if number not in accounts:
        raise KeyError(f"No account found with number {number}.")
    return accounts[number]


def main():
    menu = """
===== BANK MENU =====
1. Create account      2. Deposit          3. Withdraw
4. Transfer            5. Balance & history  6. Apply monthly interest
7. Update interest rate 8. List all accounts  9. Exit"""
    while True:
        print(menu)
        ch = input("Choose: ").strip()
        try:
            if ch == "1":
                num = input("New 10-digit account number: ").strip()
                name = input("Holder name: ").strip()
                bal = read_float("Opening balance: ")
                accounts[num] = BankAccount(num, name, bal)
                print("Account created.")
            elif ch == "2":
                acc = get_account()
                acc.deposit(read_float("Amount: "))
                print(f"Deposited. New balance: {acc.get_balance():.2f}")
            elif ch == "3":
                acc = get_account()
                acc.withdraw(read_float("Amount: "))
                print(f"Withdrawn. New balance: {acc.get_balance():.2f}")
            elif ch == "4":
                src = get_account("From account: ")
                dst = get_account("To account  : ")
                src.transfer(dst, read_float("Amount: "))
                print(f"Transfer done. Your balance: {src.get_balance():.2f}")
            elif ch == "5":
                acc = get_account()
                print(acc)
                print("--- Transaction history ---")
                for t in acc.transactions:
                    print(t)
            elif ch == "6":
                acc = get_account()
                print(f"Interest credited: {acc.add_interest():.2f} (rate {BankAccount.interest_rate}% p.a.)")
            elif ch == "7":
                BankAccount.update_interest_rate(read_float("New interest rate (%): "))
                print(f"Interest rate is now {BankAccount.interest_rate}%")
            elif ch == "8":
                print(f"Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
                for a in accounts.values():
                    print(a)
            elif ch == "9":
                print("Thank you for banking with us.")
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
