class BankAccount: 
  def __init__(self, owner, balance): 
    self.owner = owner
    self.__balance = balance
    
  @property
  def get_owner(self):
    return f"Account owner: {self.owner}"
    
  def add_money(self, amount): 
    if amount > 0:
      self.__balance += amount
      print("Deposit:", amount)
    else: 
      print("Invalid Deposit")
  
  def withdraw(self, amount): 
    if amount > 0 and amount <= self.__balance:
        self.__balance -= amount
        print("Withdrawn:", amount)
    
    else: 
      print("Invalid amount")
      
  @property
  def balance(self): 
    
    return f"Your current balance is: UGX", self.__balance
    
account1 = BankAccount("Arnold", 50000)
account1.get_owner
account1.add_money(20000)
account1.withdraw(6000)
account1.balance

  
  
    
