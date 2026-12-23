class Bank:
    def __init__(self):
        self.__accounts = {}

    def signup(self):
        email = input("Enter email: ")

        if email in self.__accounts:
            print("Account already exists!")
        else:
            password = input("Create password: ")
            self.__accounts[email] = {
                "password": password,
                "balance": 0,
                "mpin": 8879
            }
            print("Sign up successful!")

    def login(self):
        email = input("Enter email: ")
        password = input("Enter password: ")

        if email in self.__accounts:
            if self.__accounts[email]["password"] == password:
                print("Login successful!")
                self.menu(email)
            else:
                print("Wrong password!")
        else:
            print("Account not found!")

    def menu(self, email):
        user = self.__accounts[email]

        while True:
            print("\n1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Set MPIN")
            print("5. Logout")

            choice = input("Choose option: ")

            if choice == "1":
                print("Balance:", user["balance"])

            elif choice == "2":
                amount = int(input("Enter amount: "))
                if amount > 0:
                    user["balance"] += amount
                    print("Money deposited!")

            elif choice == "3":
                amount = int(input("Enter amount: "))
                if 0 < amount <= user["balance"]:
                    user["balance"] -= amount
                    print("Money withdrawn!")
                else:
                    print("Insufficient balance!")

            elif choice == "4":
                pin = input("Create 4-digit MPIN: ")
                if len(pin) == 4 and pin.isdigit():
                    user["mpin"] = pin
                    print("MPIN created!")
                else:
                    print("Invalid MPIN!")

            elif choice == "5":
                print("Logged out!")
                break

            else:
                print("Invalid choice!")


bank = Bank()

while True:
    print("===== MINI BANK =====")
    print("1. Sign Up")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        bank.signup()
    elif choice == "2":
        bank.login()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
