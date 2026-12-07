class Payment: 
  def pay(self): 
    print("Payment processing....")
    
class MobileMoney(Payment): 
  def pay(self): 
    print("Paying using Mobile Money!")
    
class BankCard(Payment): 
  def pay(self): 
    print("Paying using Bank Card!")
    
systems = [
          MobileMoney(),
          BankCard()
  ]
  
for system in systems: 
  system.pay()