class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def Deposit(self, amount):
        self.balance += amount
        print(f"{amount} is succesfully added")

    def Withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} is sucessfully withdrawn")
        else:
            print("not enough balance")

    def display(self):
        print(f"{self.name} has {self.balance}")


account = BankAccount("mira", 100)

while True:
    try:
        print("/n1. deposit")
        print("2. withdraw")
        print("3. show balance")
        print("4. exit")

        choice = input("enter a number(1-4)")

        if choice == "1":
            amount = float(input(" Enter a Amount"))
            account.Deposit(amount)

        if choice == "2":
            amount = float(input(" enter a amount"))
            account.Withdraw(amount)

        if choice == "3":
            account.display()

        if choice == "4":
            print("thank you")
            break
    except ValueError:
        print("please enter a number(1-4)")
