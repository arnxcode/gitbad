class Payment: 
  def __init__(self, amount): 
    self.amount = amount 
    
  def show_amount(self):
      return self.amount
    
class MobileMoney(Payment): 
  def __init__(self, amount, phone_number): 
    super().__init__(amount)
    self.phone_number = phone_number
    
    
  def pay(self):
        
        print("Paying using Mobile Money")
        print(f"Phone Number: {self.phone_number}")
        print(f"Payment amount: UGX {self.show_amount()}")
  
system = MobileMoney(900000, "0742557811")

system.pay()