# 1. Create a dictionary called supplier with the following information:
# Key	          Value
# name	    Lubserv Engineering
# location	Port Harcourt
# products	Lubricants
# rating     	4.8
# active	    True

suppliers= {
    "name": "Lubserv Engneering",
    "location": "Port Harcourt",
    "products":"Lubricants",
    "rating": 4.8,
    "active": True
}
print(suppliers)
print(suppliers["name"])
print(suppliers["location"])
print(suppliers["products"])
print(suppliers["rating"])

# 2. Complete these four tasks:
# 1. Add a new key called "category" with the value "Building Materials".
# 2. Add a new key called "supplier" with the value "Dangote Cement".
# 3. Update the "price" from 12000 to 13500.
# 4. Print the entire dictionary.

inventory = {
    "product": "Cement",
    "price": 12000,
    "quantity": 50,
}
inventory["category"]= "Building Materials"
inventory["supplier"] = "Dangote Cement"
inventory["price"] = 13500
print(inventory)

# 3 Complete these tasks:
# 1. Use pop() to remove "supplier".
# 2. Use del to remove "category".
# 3. Print the updated dictionary.
# 4. Use clear() to empty the dictionary.
# 5. Print the dictionary again.

inventory = {
    "product": "Cement",
    "price": 13500,
    "quantity": 50,
    "supplier": "Dangote Cement",
    "category": "Building Materials"
}
inventory.pop("supplier")
del inventory["category"]
print(inventory)
inventory.clear()
print(inventory)

#KEYS()
# 4 Print all the keys using keys().
# Add a new key called "position" with the value "Procurement Officer".
# Print all the keys again.

employee = {
    "name": "John",
    "department": "Procurement",
    "salary": 250000,
    "location": "Lagos",
    "active": True,
    "experience": 4
}
print(employee.keys())
employee["position"]= "Procurement Officer"
print(employee.keys())

# VALUES 

employee = {
    "name": "John",
    "department": "Procurement",
    "salary": 250000,
    "location": "Lagos",
    "active": True,
    "experience": 4
}
print(employee.values())
employee["salary"]=300000
print(employee.values())

# ITEMS

employee = {
    "name": "John",
    "department": "Procurement",
    "salary": 300000,
    "location": "Lagos",
    "active": True,
}
print(employee.items())
employee["department"]="Operations"
print(employee.items())

# IN & NOT IN

# Does "product" exist?
# Does "category" exist?
# Does "supplier" NOT exist?
# Does "Dangote Cement" exist as a key?

inventory = {
    "product": "Cement",
    "price": 13500,
    "quantity": 50,
    "supplier": "Dangote Cement"
}
print("product" in inventory)
print("category" in inventory)
print("supplier" not in inventory

#LOOP
#1      
inventory = {
    "product": "Cement",
    "price": 13500,
    "quantity": 50,
    "supplier": "Dangote Cement"
}

for key in inventory:
    print(key)
for value in inventory.values():
    print(value, "-Available")
for key, value in inventory.items():
    print(key, value)

#2
sales = {
    "Laptop": 15,
    "Mouse": 40,
    "Keyboard": 25
}
for products, quantities in sales.items():
    print(products, quantities)
    
#3
sales = {
    "Laptop": 15,
    "Mouse": 40,
    "Keyboard": 25,
    "Monitor": 8
}

for product, quantity in sales.items():
    if quantity > 20:
        print(product, quantity)

#4
sales = {
    "Laptop": 15,
    "Mouse": 40,
    "Keyboard": 25,
    "Monitor": 8
}

total_sales = 0

for product, quantity in sales.items():
    total_sales += quantity
    print(total_sales)




















































    
