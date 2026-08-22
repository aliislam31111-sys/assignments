#***********Grocery Cart Mangaer******************
cart=["Rice","Sugar","Flour","Cooking Oil","Tea"]
print("Create a list of grocery:",cart)
cart.insert(0,"Salt")
cart.append("Lentils")
print("After Add Two Items:",cart)
cart.remove("Flour")
print("After remove one item:",cart)
cart[4]="Milk"
print("After update one item:",cart)
for item in cart:
    print("Item in cart:",item)
print("Total number of items",len(cart))