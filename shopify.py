import quiz
print("Sophia & Arnold's Shop")
print("Your order, our profit\n")
prices = {
           "Bread" : 5000,
           "Cake" : 3500,
           "Love" : 450000,
           "Hate" : 4600
}
def show_menu():
    print("Here's our list: \n")
    for item, price in prices.items():
         print(">", item, "- UGX", price)
    
cart = [ ]


def add_item():
    try:
        name = input("Whats your order??\n ").strip().title()

        if name not in prices:
            print("Sorry, that product isn't available.")
            return
        price = prices[name]
        print("You chose", name, "for UGX", price)
        
            
        quantity = int(input(f"How many {name} do you want? \n"))

        if quantity <= 0:
            print("Quantity must be positive.")
            return

        if quantity >= 50:
            print("Bulk order!")
            return

        cart.append({"name": name, "price": price, "quantity": quantity})
        print(f"Added {quantity} {name} at UGX {price} each.")

    except ValueError:
        print("Enter valid numbers.")
       
                
def view_item():
    if not cart:
        print("Your cart is empty.")
        return

    view = input("What item? \n").strip().title()
    if any(product["name"] == view for product in cart):
        print(f"{view} is in your cart.")
    else:
        print("No product found.")
        return
    print("Your Cart: \n")
    for product in cart:
        print(product["name"], ">>", product["quantity"], "items >", product["price"])
        
def delete_item():
    if not cart:
        print("Your cart is empty.")
        return

    del_item = input("Which product? ").strip().title()
    for product in cart:
        if product["name"] == del_item:
            cart.remove(product)
            print(f"Removed {del_item}.")
            break
    else:
        print("Not found")


# First item
add_item()

# Menu loop
while True:
   
   print("\n Whats next: \n\n")
   print("1. Add items")
   print("2. View items")
   print("3. Delete items")
   print("4. See menu")
   print("5. Exit\n")
   choice = input("Your choice??? \n\n")
   
        

   if choice == "1":
        add_item()                
   elif choice == "2":
        view_item()    
   elif choice == "3":
        delete_item()
   elif choice == "4":
        show_menu()
   elif choice == "5":
        break
   else:
        print("\n Please choose again.")


def calculate_cart_total():
    
    total = 0

    for product in cart:
      total = product["price"] * product["quantity"]
         
    return total

print("\nHere's a summary of your cart:")

for product in cart:
  print(f"{product["name"]}:{product["price"]}")
  
total = calculate_cart_total()
print(f"\nYour total is UGX {total:,.2f}")