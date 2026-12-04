class Account:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance if balance>0 else False
        
    def deposit(self,amount):
        if amount<=0:
            print("Deposit must be positive.")
        else:
            self.balance+=amount
    
    
    def withdraw(self,amount):
        if amount<= self.balance:
            
            self.balance-=amount
        else:
            print("Check aagain ")
    
    def display_info(self):
        print("Owner : ",self.owner)
        print("Balance : ",self.balance)
    
 
class SavingAccount(Account):
    def __init__(self, owner, balance,interest_rate):
        super().__init__(owner, balance)
        self.interest_rate=interest_rate
        
    def calculate_interest(self):
        return self.balance * self.interest_rate/100
    
    def display_info(self):
        print("Saving Account")
        super().display_info()
        print(f"Interest Rate : {self.interest_rate}%")
        print("Interest : ",self.calculate_interest())
        
class CurrentAccount(Account):
    def __init__(self, owner, balance,overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit=overdraft_limit
        
    def withdraw(self, amount):
        # return super().withdraw(amount)
        if amount <= self.balance + self.overdraft_limit:
            self.balance-=amount
        else:
            print("Overdraft limit exceeded")
    
    def display_info(self):
        print("Current Account")
        return super().display_info()
        print("Overdraft Limit : ",self.overdraft_limit)
        
        
        
        
savings = SavingAccount("Cheata", 2000, 5)
current = CurrentAccount("visal", 2000, 500)

savings.display_info()

current.display_info()

