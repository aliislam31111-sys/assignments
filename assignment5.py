#****************Product Inventory Manager*************
product={
    "Name":"laptop",
    "Price":"45 thousand",
    "Quantity":"15"
}
print(f"product:{product["Name"]},Price:{product["Price"]},quantity:{product["Quantity"]}")
#***********update Price**********************
product["Price"]="50 thousand"
print(f"After Update Price:{product['Price']}")
#*************Add Category******************
product["category"]="Electronics"
print(f"After Add Category:{product['category']}")
#*************existance or not  of Discount key*********************
if "discount" in product:
    print("the discount key exist in the product dictionary")
else:
    print("the discount key does not exist in the product dictionary")
#**********bonus******************
product2={
    "Name":"Mobile",
    "Price":"35 thousand",
    "Quantity":"25"
}
share_info={"store":"Tech Central in Lahore"}
product.update(share_info)
product2.update(share_info)
print("\n--Final Result Product--")
print(product)
print("\n--Final Result Product2--")
print(product2)