import hashlib

class BankAccount:
    bank_name = 'Karnataka Bank'
    branch = 'Yelahanka New Town'

    def __init__(self, username, password, balance=0):
        self.username = username
        self.password = self.hash_password(password)
        self.balance = balance
        self.transactions = []

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def check_password(self, password):
        return self.password == self.hash_password(password)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited {amount}")
            print(f'Deposited: {amount}')
        else:
            print('Invalid deposit amount')

    def withdraw(self, amount):
        if amount <= 0:
            print('Invalid amount')
        elif amount > self.balance:
            print('Insufficient balance')
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn {amount}")
            print(f'Withdrawn: {amount}')

    def display_balance(self):
        print(f'\nAccount Holder: {self.username}')
        print(f'Balance: {self.balance}')

    def show_transactions(self):
        print("\n--- Transaction History ---")
        if not self.transactions:
            print("No transactions yet")
        else:
            for t in self.transactions:
                print(t)

    def options(self):
        while True:
            print("\n--- Banking Menu ---")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Display Balance")
            print("4. Transaction History")
            print("5. Logout")

            choice = safe_int_input("Enter choice: ")

            if choice == 1:
                amount = safe_int_input("Enter deposit amount: ")
                self.deposit(amount)

            elif choice == 2:
                amount = safe_int_input("Enter withdraw amount: ")
                self.withdraw(amount)

            elif choice == 3:
                self.display_balance()

            elif choice == 4:
                self.show_transactions()

            elif choice == 5:
                print("Logging out...")
                break

            else:
                print("Invalid choice")


# ---------------- Utility Functions ---------------- #

def safe_int_input(msg):
    try:
        return int(input(msg))
    except ValueError:
        print("Please enter a valid number")
        return 0


# ---------------- Database ---------------- #

users = {}


# ---------------- Features ---------------- #

def register():
    print("\n--- Register ---")
    username = input("Enter username: ").strip()

    if username in users:
        print("User already exists!")
        return

    password = input("Enter password: ").strip()

    if len(password) < 4:
        print("Password too short!")
        return

    users[username] = BankAccount(username, password)
    print("Registration successful!")


def login():
    print("\n--- Login ---")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    user = users.get(username)

    if user and user.check_password(password):
        print("Login successful!")
        user.options()
    else:
        print("Invalid credentials")


def main_menu():
    while True:
        print("\n===== Main Menu =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = safe_int_input("Enter choice: ")

        if choice == 1:
            register()

        elif choice == 2:
            login()

        elif choice == 3:
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


# ---------------- Start ---------------- #
main_menu()