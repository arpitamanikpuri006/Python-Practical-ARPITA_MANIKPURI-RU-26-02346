# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 4.0         # class variable (percent per annum)
    OVERDRAFT_LIMIT = 500.0

    def __init__(self, owner, account_no, opening_balance=0.0):
        if not BankAccount.validate_account_no(account_no):
            raise ValueError("Account number must be 10 digits.")
        self.owner = owner
        self._account_no = account_no          # protected
        self.__balance = float(opening_balance)  # private
        self._history = []
        BankAccount.total_accounts += 1

    @property
    def account_no(self):
        return self._account_no

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._history.append(f"Deposit   +{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if self.__balance - amount < -BankAccount.OVERDRAFT_LIMIT:
            raise ValueError("Overdraft limit exceeded.")
        self.__balance -= amount
        self._history.append(f"Withdraw  -{amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        try:
            other.deposit(amount)
        except Exception:
            self.__balance += amount     # roll back on failure
            raise
        self._history.append(f"Transfer  -{amount:.2f} to {other.account_no}")

    def show(self):
        print(f"\nOwner: {self.owner} | A/C: {self._account_no} | Balance: {self.__balance:.2f}")
        for line in self._history[-5:]:
            print("   ", line)

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account_no(acc):
        return isinstance(acc, str) and len(acc) == 10 and acc.isdigit()

def find(accounts, acc_no):
    if acc_no not in accounts:
        raise KeyError(f"No account {acc_no}.")
    return accounts[acc_no]

def main():
    accounts = {}
    while True:
        print("\n===== Banking Menu =====")
        print("1. Open account  2. Deposit  3. Withdraw  4. Transfer")
        print("5. View account  6. Set interest rate (class method)  7. Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                owner = input("Owner name: ")
                acc = input("10-digit account number: ")
                opening = float(input("Opening balance: "))
                acc_obj = BankAccount(owner, acc, opening)
                accounts[acc] = acc_obj
                print(f"Account {acc} opened. Total accounts: {BankAccount.total_accounts}")
            elif choice == "2":
                find(accounts, input("Account no: ")).deposit(float(input("Amount: ")))
            elif choice == "3":
                find(accounts, input("Account no: ")).withdraw(float(input("Amount: ")))
            elif choice == "4":
                src = find(accounts, input("From account: "))
                dst = find(accounts, input("To account: "))
                src.transfer(dst, float(input("Amount: ")))
            elif choice == "5":
                find(accounts, input("Account no: ")).show()
            elif choice == "6":
                BankAccount.set_interest_rate(float(input("New rate (%): ")))
                print(f"Interest rate is now {BankAccount.interest_rate}%")
            elif choice == "7":
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
