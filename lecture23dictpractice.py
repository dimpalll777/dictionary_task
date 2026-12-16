# 2. Practice Tasks
# Solve all questions using for loop, dictionary indexing, and basic calculations.
# A. Basic filtering

products = {
    101: {"pname": "Laptop", "category": "Electronics", "brand": "HP", "mrp": 55000},
    102: {"pname": "Mobile", "category": "Electronics", "brand": "Samsung", "mrp": 25000},
    103: {"pname": "Headphones", "category": "Electronics", "brand": "Boat", "mrp": 1500},
    104: {"pname": "Office Chair", "category": "Furniture", "brand": "Godrej", "mrp": 8500},
    105: {"pname": "Table", "category": "Furniture", "brand": "Ikea", "mrp": 12000},
    106: {"pname": "Shoes", "category": "Footwear", "brand": "Nike", "mrp": 4500},
    107: {"pname": "Smart Watch", "category": "Electronics", "brand": "Noise", "mrp": 3000},
    108: {"pname": "Backpack", "category": "Accessories", "brand": "Wildcraft", "mrp": 1800},
    109: {"pname": "Television", "category": "Electronics", "brand": "Sony", "mrp": 42000},
    110: {"pname": "Mixer Grinder", "category": "Home Appliances", "brand": "Prestige", "mrp": 3500}
}

# 1. Print the names of all products.
for id, details in products.items():
    print(details["pname"])


# 2. Print the product ID and name of every product.
for id, details in products.items():
    # print(id)
    name = id,details["pname"]
    print(name)


# 3. Print all products belonging to the Electronics category.
for id, details in products.items():
    if details['category'] == "Electronics":
        print(details['pname'])


# 4. Print all products whose MRP is greater than rs. 5,000.
for id,details in products.items():
    if details['mrp'] >= 5000:
        print(details['pname'])


# 5. Print all products whose MRP is less than rs. 3,000.
for id,details in products.items():
    if details['mrp'] <= 3000:
        print(details['pname'])


# 6. Print all products manufactured by the brand Samsung.
for id,details in products.items():
    if details['brand'] == 'samsung':
        print(details["pname"])


# 7. Print the names and MRP of all products belonging to the Furniture category.
for id, details in products.items():
    if details['category'] == 'Furniture':
        print(details['pname'],details['mrp'])


# 8. Print all products whose category is Electronics and MRP is greater than rs.10,000.
for id, details in products.items():
    if details['category'] == 'Electronics' and details['mrp'] >= 10000:
        print(details['pname'])




products = {
    101: {"pname": "Laptop", "category": "Electronics", "brand": "HP", "mrp": 55000},
    102: {"pname": "Mobile", "category": "Electronics", "brand": "Samsung", "mrp": 25000},
    103: {"pname": "Headphones", "category": "Electronics", "brand": "Boat", "mrp": 1500},
    104: {"pname": "Office Chair", "category": "Furniture", "brand": "Godrej", "mrp": 8500},
    105: {"pname": "Table", "category": "Furniture", "brand": "Ikea", "mrp": 12000},
    106: {"pname": "Shoes", "category": "Footwear", "brand": "Nike", "mrp": 4500},
    107: {"pname": "Smart Watch", "category": "Electronics", "brand": "Noise", "mrp": 3000},
    108: {"pname": "Backpack", "category": "Accessories", "brand": "Wildcraft", "mrp": 1800},
    109: {"pname": "Television", "category": "Electronics", "brand": "Sony", "mrp": 42000},
    110: {"pname": "Mixer Grinder", "category": "Home Appliances", "brand": "Prestige", "mrp": 3500}
}

# B. Counting tasks
# 9. Count the total number of products in the dictionary.
print("Total number of products:", len(products))


# 10. Count how many products belong to the Electronics category.
count = 0
for id, details in products.items():
    if details['category'] == 'Electronics':
        count += 1
print("total electronics products:",count)


# 11. Count how many products have an MRP greater than rs.5,000.
count = 0
for id, details in products.items():
    if details['mrp'] >= 5000:
        count += 1
print("total number of products mrp greater than 5000: ",count)


# 12. Count how many products belong to the Furniture category.
count = 0
for id, details in products.items():
    if details['category'] == 'Furniture':
        count += 1
print("total number of furniture: ",count)


# 13. Count how many products are manufactured by the brand Boat.
count = 0
for id, details in products.items():
    if details['brand'] == 'Boat':
        count += 1
print("total number of brand Boat: ",count)

    
# 14. Count how many products have an MRP between rs.2,000 and rs.10,000.
count = 0
for id,details in products.items():
    if details['mrp'] >= 2000 and details['mrp'] <= 10000:
        count += 1
print("total number of products in between 20000 to 10000: ",count)




products = {
    101: {"pname": "Laptop", "category": "Electronics", "brand": "HP", "mrp": 55000},
    102: {"pname": "Mobile", "category": "Electronics", "brand": "Samsung", "mrp": 25000},
    103: {"pname": "Headphones", "category": "Electronics", "brand": "Boat", "mrp": 1500},
    104: {"pname": "Office Chair", "category": "Furniture", "brand": "Godrej", "mrp": 8500},
    105: {"pname": "Table", "category": "Furniture", "brand": "Ikea", "mrp": 12000},
    106: {"pname": "Shoes", "category": "Footwear", "brand": "Nike", "mrp": 4500},
    107: {"pname": "Smart Watch", "category": "Electronics", "brand": "Noise", "mrp": 3000},
    108: {"pname": "Backpack", "category": "Accessories", "brand": "Wildcraft", "mrp": 1800},
    109: {"pname": "Television", "category": "Electronics", "brand": "Sony", "mrp": 42000},
    110: {"pname": "Mixer Grinder", "category": "Home Appliances", "brand": "Prestige", "mrp": 3500}
}

# C. Calculation tasks
# 15. Calculate the total MRP of all products.
total_mrp = 0
for id, details in products.items():
    total_mrp = total_mrp + details['mrp']
print("Total MRP of all products:", total_mrp)

    
# 16. Calculate the total MRP of all Electronics products.
total_mrpE = 0
for id, details in products.items():
    if details['category'] == 'Electronics':
        total_mrpE = total_mrpE + details['mrp']
print("total mrp of elctronics products: ",total_mrpE)


# 17. Calculate the total MRP of all Furniture products.
total_mrpF = 0
for id, details in products.items():
    if details['category'] == 'Furniture':
        total_mrpF = total_mrpF + details['mrp']
print("total no of mrp of furniture products: ",total_mrpF)


# 18. Calculate the average MRP of all products.
total_mrp = 0
for id, details in products.items():
    total_mrp = total_mrp + details['mrp']
    avg_mrp = total_mrp/len(products)
print("average mrp of all products:",avg_mrp)

    
# 19. Calculate the average MRP of Electronics products only.
total_mrpE = 0
count = 0
for id, details in products.items():
    if details['category'] == 'Electronics':
        total_mrpE = total_mrpE + details['mrp']
        count += 1
avg_mrpE = total_mrpE/count
print("average mrp of electronics products only: ",avg_mrpE)


#20. Calculate the total MRP of products manufactured by Samsung and Sony.
total_mrp = 0
for id, details in products.items():
    if details['brand'] == 'Sony' or details['brand'] == 'Samsung':  #here only one key is present so we used either or condition
        total_mrp = total_mrp + details['mrp']
print("total mrp of soni and samsung products: ",total_mrp)


# 21. Calculate the total MRP of products whose MRP is greater than rs.10,000.
total_mrp = 0
for id, details in products.items():
    if details['mrp'] > 10000:
        total_mrp = total_mrp + details['mrp']
print("total mrp of products greather than 10,000: ",total_mrp)


# 22. Calculate the total MRP of products whose category is Electronics and brand is Samsung.
total_mrp = 0
for id, details in products.items():
    if details['category'] == 'Electronics' and details['brand'] == 'Samsung':
        total_mrp = total_mrp + details['mrp']
print("total mrp of products whose category is electronics and brand is samsung: ",total_mrp)