class account():
    def __init__(self,ac_holder_name,ac_number,ac_balance,ac_type,ac_pin):
        self.ac_holder_name = ac_holder_name
        self.ac_number = ac_number
        self.ac_pin = ac_pin
        self.ac_balance = ac_balance
        self.ac_type = ac_type

    def display_account_details(self):
        if self.pin(self.ac_pin, self.ac_type):
            print(f"Account Holder Name: {self.ac_holder_name}")
            print(f"Account Number: {self.ac_number}")
            print(f"Account Balance: {self.ac_balance}")
            print(f"Account Type: {self.ac_type}")
            print(f"Account Pin: {self.ac_pin}")
        else:
            print("Incorrect pin or account type. Cannot display account details.")

    def display_balance(self):
        print(f"Your current balance is: {self.ac_balance}")

    def pin(self,ac_pin,ac_type):
            password = int(input("Enter your pin: "))
            account_type = input("Enter your account type: ").lower()
            if password == ac_pin and account_type == self.ac_type:        
                return True
            else:
                print("Incorrect pin or account type. Transaction failed.")
                return False

    def deposit(self):
        if self.pin(self.ac_pin, self.ac_type):
            depposit_amount = float(input("Enter the amount to deposit: "))
            self.ac_balance += depposit_amount
            choice_for_display = input("Do you want to display your balance? (yes/no): ").lower()
            if choice_for_display == 'yes':
                self.display_balance()
            else:
                print(f"{self.ac_holder_name}, your new balance is: {self.ac_balance}")
        else:
            print("Deposit failed due to incorrect pin or account type.")

    def withdraw(self):
        if self.pin(self.ac_pin, self.ac_type):
            withdraw_amount = float(input("Enter the amount to withdraw: "))
            if withdraw_amount <= self.ac_balance:
                self.ac_balance -= withdraw_amount
                choice_for_display = input("Do you want to display your balance? (yes/no): ").lower()
                if choice_for_display == 'yes':
                    self.display_balance()
                else:
                    print(f"{self.ac_holder_name}, {withdraw_amount} has been withdrawn from your account. Your new balance is: {self.ac_balance}")
            else:
                print("Insufficient funds for this withdrawal.")
        else:
            print("Withdrawal failed due to incorrect pin or account type.")

    def change_pin(self):
        if self.pin(self.ac_pin, self.ac_type):
            new_pin = int(input("Enter your new pin: "))
            self.ac_pin = new_pin
            print("Pin changed successfully.")
        else:
            print("Pin change failed due to incorrect pin or account type.")  

    def transfer(self):
        if self.pin(self.ac_pin, self.ac_type):
            recipient_account_number = input("Enter the recipient's account number: ")
            transfer_amount = float(input("Enter the amount to transfer: "))
            if transfer_amount <= self.ac_balance:
                self.ac_balance -= transfer_amount
                print(f"Transfer of {transfer_amount} to account number {recipient_account_number} successful. Your new balance is: {self.ac_balance}")
            else:
                print("Insufficient funds for this transfer.")
        else:
            print("Transfer failed due to incorrect pin or account type.")


for i in range(1000,9999):
    ac_holder_name = input("Enter account holder name: ")
    ac_number = input("Enter account number: ")
    ac_balance = float(input("Enter initial balance: "))
    ac_pin = int(input("Enter your pin: "))
    ac_type = input("Enter account type (savings/current): ").lower()
    account1 = account(ac_holder_name, ac_number, ac_balance, ac_type, ac_pin)
    print(f"Account created successfully! Your account pin is: {account1.ac_pin}")
    choice = input("Do you want to perform any operations? ").lower()
    if choice == 'yes':
        print("Available operations:")
        print("1. Change pin")
        print("2. Transfer money")
        print("3. Deposit money")
        print("4. Withdraw money")
        print("5. Display balance")
        choice = input("Enter your choice: ").lower()   
    set_methods = {
        'change pin': account1.change_pin,
        'transfer money': account1.transfer,
        'deposit money': account1.deposit,
        'withdraw money': account1.withdraw,
        'display balance': account1.display_balance
    }
    if choice in set_methods:
        set_methods[choice]()
    else:
        print("Invalid choice. Please select a valid option.")
        break

    