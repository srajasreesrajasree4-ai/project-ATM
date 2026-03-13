from abc import ABC, abstractmethod
class ATMBase(ABC):
    @abstractmethod
    def check_balance(self):
        pass
    @abstractmethod
    def deposite(self):
        pass
    @abstractmethod
    def withdraw(self):
        pass
class ATM(ATMBase):
    def __init__(self):
        self.__balance=46600
        self.transactions=[]
    def check_balance(self):
        print("your balance:",self.__balance)
    def deposite(self):
        amount = int(input("enter amount to deposite: "))
        self.__balance = self.__balance + amount
        self.transactions.append("deposited" + str(amount))
        print("deposite successful")
    def withdraw(self):
        amount = int(input("enter amount to withdraw:"))
        if amount <= self.__balance:
            self.__balance = self.__balance - amount
            self.transactions.append("withdraw" + str(amount))
            print("please collect your money")
        else:
            print("insufficient balance")
        def show_transactions(self):
            print("transaction history")
            for t in self.transactions:
                print(t)
atm=ATM()
while True:
    print("\n=====ATM MENU=====")
    print("1. Check balance")
    print("2. deposite")
    print("3. withdraw")
    print("4. transactions")
    print("5. Exit")

    choice = int(input("enter your choice: "))

    if choice == 1:
        atm.check_balance()
    elif choice == 2:
        atm.deposite()
    elif choice == 3:
        atm.withdraw()
    elif choice == 4:
        atm.show_transactions()
    elif choice == 5:
        print("Thank you for using ATM")
        break
    else:
        print("invalid choice")
            
