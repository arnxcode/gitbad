class BankAccount: 
  def __init__(self, owner, balance): 
    self.owner = owner
    self.balance = balance
  
  def get_owner(self): 
    print("Account owner:", self.owner )
    
  def add_money(self): 
    deposit = 0
    for money in self.balance: 
      deposit += money.add_money()
    print("Deposit:", deposit)
  
  def show_balance: 
    print("Your current balance is: UGX", self.balance)
    
account1 = BankAccount("Arnold", 50000)
account1.add_money()
account1.add_money(20000)
account1.show_balance()
  
  
    
    