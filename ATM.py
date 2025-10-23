class ATM:
    def __init__(self, pin, initial_balance=0):
        self.pin = pin
        self.balance = initial_balance

    def check_balance(self):
        print("Current balance:", self.balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount, "\nNew balance:", self.balance)
        else:
            print("The value is incorrect")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance.\nAvailable balance:", self.balance)
        elif amount <= 0:
            print("Invalid amount.")
        else:
            self.balance -= amount
            print("Withdrawn:", amount, "\nNew balance:", self.balance)

    def change_pin(self, new_pin):
        if len(new_pin) == 4 and new_pin.isdigit():
            self.pin = new_pin
            print("PIN changed successfully.")
        else:
            print("New PIN must contain only 4 digits.")

def atm_menu(atm):
    entered_pin = input("Enter your 4-digit PIN to access ATM: ")
    if entered_pin != atm.pin:
        print("Incorrect PIN! Access denied.")
        return

    print("PIN accepted. Welcome to our ATM\n")

    while True:
        print("\n   ATM Menu   ")
        print("1. Check Balance ")
        print("2. Deposit  ")
        print("3. Withdraw ")
        print("4. Change PIN")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            atm.check_balance()
        elif choice == "2":
            amount = float(input("Enter amount to deposit:   "))
            atm.deposit(amount)
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            atm.withdraw(amount)
        elif choice == "4":
            new_pin = input("Enter new 4-digit PIN:   ")
            atm.change_pin(new_pin)
        elif choice == "5":
            print("Thank you for using this ATM . Goodbye  ")
            break
        else:
            print("Invalid. Please try again.")


pin=ATM("1998", 4000)
atm_menu(pin)
