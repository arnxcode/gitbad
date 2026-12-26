items = ["Bread", "Wine", "Love", "Hate"]
cart = []
def add_to_cart(cart, product):
    for existing in cart:
        if existing["name"] == product["name"]:
            existing["quantity"] += product["quantity"]
            existing["price"] = product["price"]
            return
    cart.append(product)  # lined up with "for", not inside it

while True:
  
    try:
        name = input("Product name:\n").strip().upper()

        if name.title() in items:
            print(name, "is in our list")

        product = {
            "name": name,
            "price": float(input("At which price??\n")),
            "quantity": int(input(f"How many {name} do you want??\n")),
        }

        if product["quantity"] >= 50:
            print("Bulk order!")

        print("We'll get your", product["quantity"], product["name"],
              "at UGX", product["price"])

        add_to_cart(cart, product)

    except ValueError:
        print("Enter valid things")
        continue

    again = input("Add another product? (y/n)\n").lower()
    if again != "y":
        break

print("\nHere's a summary of your cart:")
total = 0
for product in cart:
    line_total = product["price"] * product["quantity"]
    print(product["name"], ":", product["quantity"], "x", product["price"], "=", line_total)
    total += line_total

print("Total is", total)