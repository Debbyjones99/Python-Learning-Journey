# INDEXING

products=["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]

print(products[0])
print(products[2])
print(products[4])

# NAGATIVE INDEXING

products=["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]

print(products[-1])
print(products[-3])
print(products[-5])

# TO MODIFY A LIST

products=["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]
products[3]="Tablet"
products[-2]="Tablet"
print(products)

# APPEND TO ADD TO THE LIST 

products = ["Cement", "Sand", "Tiles"]
products.append("Paint",)
products.append("Roofing sheets")

print(products)
print(len(products))

# INSERT TO ADD TO THE LIST WITH A PARTICULAR INDEX

products = ["Cement", "Sand", "Tiles", "Paint"]
products.insert(2, "Generator")
print(products)

# POP TO REMOVE A PARTICULAR ITEM

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]
products.pop(2)
print(products)

# TO STORE THE REMOVED ITEM AS A VARIABLE

products = ["Cement", "Sand", "Tiles", "Paint", "Generator"]
removed_product = products.pop()
print(removed_product)
print(products)

# EXERCISE 1

# Print the number of items in the list using len().
# Add "Iron rods" using append().
# Replace "Sand" with "Blocks" using indexing.
# Remove "Paint" using remove().
# Print the final list.

products = ["Cement", "Sand", "Tiles", "Paint", "Generator"]
print(len(products))
products.append("Iron rods")
products[1]= "Blocks"
products.remove("Paint")
print(products)

# exercise 2

#products = ["Cement", "Sand", "Tiles", "Paint", "Generator"]

# Perform the following tasks in order:
# 1. Print the number of products using len().
# 2. Remove "Generator" using pop() and store it in a variable called removed_product.
# 3. Print removed_product.
# 4. Add "Iron rods" using append().
# 5. Replace "Sand" with "Granite" using negative indexing.
# 6. Print the updated list.

products = ["Cement", "Sand", "Tiles", "Paint", "Generator"]

print(len(products))
removed_product= products.pop(4)
print(removed_product)
products.append("Iron rods")
products[-4]= "Granite"
print(products)

# DEL USE TO DELETE AN ITEM

# EXERCISE 
# products = ["Cement", "Sand", "Tiles", "Paint", "Generator"]

# print(len(products))
# removed_product= products.pop(4)
# print(removed_product)
# products.append("Iron rods")
# products[-4]= "Granite"
# print(products)

equipment = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]

del equipment[1]
equipment.insert(1, "Scanner")
equipment.append("Projector")
equipment[4]="Router"
print(len(equipment))
equipment.sort()
print(equipment)

# SORTS() USED TO ARRANGE LIST FROM ALPHABETICAL OR UMERICAL ORDER

materials = ["Roofing sheets", "Cement", "Blocks", "Paint", "Tiles"]

materials.sort()
print(materials)

#sort(reverse=True) USED TO STORE A LIST IN DECENDING ORDER

prices = [45000, 12000, 8000, 35000, 15000]

prices.sort(reverse=True)
print(prices)

# REVERSE IT TURNS THE LIST WITHOUT SORTING THEM

materials = ["Tiles", "Cement", "Paint", "Sand", "Blocks"]

materials.reverse()
print(materials)

# CLEAR REMOVE ALL ITEMS FROM THE LIST, LEAVING THE LIST EXISTING

equipment = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]
equipment.clear()
print(equipment)

#SLICING HELPS WITH EXTRACTING A CERTAIN PORTION OF A LSIT
# STRUCTURE: LIST_NAME[START:STOP]

# EXERCISE 1
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]
print(products[1:4])

#EXERCISE 2
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]
print(products[-3:])

#SLICING WITH A STOP
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]
print(products[0:5:2])

# EXERCISE 
# products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer", "Router"]
# Exercise 1
# Write code to print:
# - Mouse
# - Keyboard
# - Monitor
# Use slicing.
# Exercise 2
# Write code to print:
#- Laptop
# - Keyboard
# - Printer
# Use slicing with a step.
# Exercise 3
# Write code to print the last three items in the list using negative indexing and slicing

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer", "Router"]
print(products[1:4])

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer", "Router"]
print(products[0:5:2])

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer", "Router"]
print(products[-3:])





























































