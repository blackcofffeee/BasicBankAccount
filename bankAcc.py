class BankAccount:

    def __init__(self):
        self.balance = 1000
        print('Welcome to the Bank!')

    def PIN(self):
        pin = int(input('Enter your PIN: '))
        pin0 = 1234
        attempt = 0
        max_attempts = 3
        while pin != pin0:
            attempt += 1
            pin = int(input('Invalid PIN. Enter your PIN again: '))
            print("Attempt", attempt, "of", max_attempts)
            if attempt == max_attempts:
                print('Too many incorrect attempts. Exiting.')
                exit()

            if pin == pin0:
                print('PIN accepted!')

    def deposit(self):
        amount = float(input("Amount to deposit: "))
        self.balance += amount
        print("\nThe amount was deposited successfully! ", amount)

    def withdraw(self):
        amount = float(input("Amount to withdraw: "))
        if self.balance >= amount:
            self.balance -= amount
            print("\nThe amount was withdrew successfully: ", amount, "\n"
            "Your balance is: ", self.balance)
        else:
            print("\nInsufficient funds! ")

    def display(self):
        print("\nYour balance is: ", self.balance)

    

if __name__ == "__main__":
    s = BankAccount()
    s.PIN()
    while True:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Display Balance")
        print("4. Exit")

        choice = input("Choose option (1-4): ")

        if choice == '1':
            s.deposit()
        elif choice == '2':
            s.withdraw()
        elif choice == '3':
            s.display()
        elif choice == '4':
            print("Have a nice day! ")
            break
        else:
            print("Invalid choice! Please choose a valid option.")

        print("\nWould you like to choose another option?\n" \
        "1. Yes\n" \
        "2. No")
        again = int(input("Your option: "))
        if again != 1:
            print("Have a nice day! ")
            break