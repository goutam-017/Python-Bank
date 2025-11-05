import sqlite3

class Bank:
    def __init__(self):
        # Connect to the database
        self.conn = sqlite3.connect("bank.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        """Create table if not exists"""
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            account_number INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            balance REAL DEFAULT 0.0
        )
        """)
        self.conn.commit()

    # -------------------- Account Operations --------------------

    def create_account(self, username, password, balance=0.0):
        """Create a new bank account"""
        try:
            self.cursor.execute(
                "INSERT INTO accounts (username, password, balance) VALUES (?, ?, ?)",
                (username, password, balance)
            )
            self.conn.commit()
            print(f"✅ Account created successfully for '{username}' with ₹{balance} balance.\n")
        except sqlite3.IntegrityError:
            print("❌ User is already exists. Please choose a different one.\n")

    def authenticate(self, username, password):
        """Check if username and password match"""
        self.cursor.execute(
            "SELECT account_number FROM accounts WHERE username=? AND password=?",
            (username, password)
        )
        result = self.cursor.fetchone()
        if result:
            print(f"✅ Login successful! Welcome, {username}.\n")
            return result[0]  # return account_number
        else:
            print("❌ Invalid username or password.\n")
            return None

    def credit(self, account_number, amount):
        """Credit money into the account"""
        if amount <= 0:
            print("❌ Invalid amount to credit.\n")
            return

        balance = self.get_balance(account_number)
        if balance is not None:
            new_balance = balance + amount
            self.update_balance(account_number, new_balance)
            print(f"✅ ₹{amount} credited successfully!")
            self.show_balance(account_number)

    def debit(self, account_number, amount):
        """Debit money from the account"""
        if amount <= 0:
            print("❌ Invalid amount to debit.\n")
            return

        balance = self.get_balance(account_number)
        if balance is not None:
            if amount > balance:
                print("⚠️ Insufficient Balance.\n")
            else:
                new_balance = balance - amount
                self.update_balance(account_number, new_balance)
                print(f"✅ ₹{amount} debited successfully!")
                self.show_balance(account_number)

    def get_balance(self, account_number):
        """Fetch the current balance"""
        self.cursor.execute("SELECT balance FROM accounts WHERE account_number=?", (account_number,))
        result = self.cursor.fetchone()
        if result:
            return result[0]
        else:
            print("❌ Account not found.\n")
            return None

    def update_balance(self, account_number, new_balance):
        """Update the balance in the database"""
        self.cursor.execute("UPDATE accounts SET balance=? WHERE account_number=?", (new_balance, account_number))
        self.conn.commit()

    def show_balance(self, account_number):
        """Display current balance"""
        self.cursor.execute("SELECT username, balance FROM accounts WHERE account_number=?", (account_number,))
        result = self.cursor.fetchone()
        if result:
            username, balance = result
            print(f"💰 Current Balance for {username}: ₹{balance}\n")

    def close_connection(self):
        """Close the database connection"""
        self.conn.close()


# -------------------- Menu System --------------------

def main():
    bank = Bank()

    while True:
        print("🏦 Welcome to Python Bank System")
        print("➡️  Enter 1 to Create New Account.")
        print("➡️  Enter 2 to Login to Existing Account.")
        print("➡️  Enter 3 to Exit.")

        choice = input("➡️  Enter a number according your choice (1-3): ")

        if choice == '1':
            username = input("Enter Your Fullname: ").strip()
            password = input("Enter new password: ").strip()
            balance = float(input("Enter initial deposit amount: ₹"))
            bank.create_account(username, password, balance)

        elif choice == '2':
            print("Username is your fullname...")
            username = input("Enter username: ").strip()
            password = input("Enter password: ").strip()
            acc_num = bank.authenticate(username, password)

            if acc_num:
                while True:
                    print("\n---- Banking Menu ----")
                    print("➡️  Enter 1 to Credit Amount.")
                    print("➡️  Enter 2 to Debit Amount.")
                    print("➡️  Enter 3 to Show Balance.")
                    print("➡️  Enter 4 to Logout.")

                    ch = input("Choose an option (1-4): ")

                    if ch == '1':
                        amount = float(input("Enter amount to credit: ₹"))
                        bank.credit(acc_num, amount)
                    elif ch == '2':
                        amount = float(input("Enter amount to debit: ₹"))
                        bank.debit(acc_num, amount)
                    elif ch == '3':
                        bank.show_balance(acc_num)
                    elif ch == '4':
                        print("🔒 Logged out successfully.\n")
                        break
                    else:
                        print("❌ Invalid option.\n")

        elif choice == '3':
            print("👋 Thank you for using Python Bank!")
            bank.close_connection()
            break

        else:
            print("❌ Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
