name= input("Enter customer Name: ")
nums_items = int(input("Number of items : "))
items = []
total_amount = 0
for i in range (nums_items):
    item_name = input("Enter item name : ")
    qty = int(input("Enter number of quantity : "))
    price = float(input("Enter the price : "))
    amount = qty * price
    total_amount += amount
    items.append ((item_name, qty, price, amount ))
# print("\nShopping Bill")
# print("Customer_name:",customer_name)
# for item in items:
#     print("Item Name : i")
print("\n===== BILL =====")
print(f"{'Item':15}{'Qty':10}{'Rate':10}{'Amount':10}")
print("-" * 45)

total = 0
for item in items:
    print(f"{item[0]:15}{item[1]:<10}{item[2]:<10}{item[3]:<10}")
    total += item[3]

print("-" * 45)
print(f"Total Amount: {total}")

