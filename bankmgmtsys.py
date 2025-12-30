class BankManagementSystem:
    def __init__(self):
        self.accounts = []

    def create_account(self):
        account = {
            "account_no": input("Enter Account Number: "),
            "name": input("Enter Account Holder Name: "),
            "balance": float(input("Enter Initial Balance: "))
        }
        self.accounts.append(account)
        print("Account created successfully")

    def deposit(self):
        acc_no = input("Enter Account Number: ")
        amount = float(input("Enter Deposit Amount: "))

        for acc in self.accounts:
            if acc["account_no"] == acc_no:
                acc["balance"] += amount
                print("Amount deposited")
                print(f"Current Balance: {acc['balance']}")
                return

        print("Account not found")

    def withdraw(self):
        acc_no = input("Enter Account Number: ")
        amount = float(input("Enter Withdrawal Amount: "))

        for acc in self.accounts:
            if acc["account_no"] == acc_no:
                if acc["balance"] >= amount:
                    acc["balance"] -= amount
                    print("Withdrawal successful")
                    print(f"Current Balance: {acc['balance']}")
                else:
                    print("Insufficient balance")
                return

        print("Account not found")

    def check_balance(self):
        acc_no = input("Enter Account Number: ")

        for acc in self.accounts:
            if acc["account_no"] == acc_no:
                print(f"Current Balance: {acc['balance']}")
                return

        print("Account not found")

    def close_account(self):
        acc_no = input("Enter Account Number to close: ")

        for acc in self.accounts:
            if acc["account_no"] == acc_no:
                self.accounts.remove(acc)
                print("Account closed successfully")
                return

        print("Account not found")

    def view_accounts(self):
        if not self.accounts:
            print("No accounts available")
            return

        print("\n--- Account List --- \n")
        for acc in self.accounts:
            print(
                f"Account No: {acc['account_no']}, "
                f"Name: {acc['name']}, "
                f"Balance: {acc['balance']}"
            )

    def menu(self):
        while True:
            print("\n--- Bank Management System --- \n")
            print("\n--- Choose below command number --- \n")
            print("1. Create Account")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Check Balance")
            print("5. Close Account")
            print("6. View All Accounts")
            print("7. Exit")

            cmd_choice = input("Enter your cmd choice: ")

            if cmd_choice == "1":
                self.create_account()
            elif cmd_choice == "2":
                self.deposit()
            elif cmd_choice == "3":
                self.withdraw()
            elif cmd_choice == "4":
                self.check_balance()
            elif cmd_choice == "5":
                self.close_account()
            elif cmd_choice == "6":
                self.view_accounts()
            elif cmd_choice == "7":
                print("Thank you for using Bank System")
                break
            else:
                print("Invalid choice")



bank = BankManagementSystem()
bank.menu()
