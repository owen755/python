# variables
store_name = "my store"
tax_rate = 0.08
free_bag_limit = 3
is_store_open = True
# user input
first_name = input("Enter your first name: ")
item_price = float(input("Enter the item price: "))
quantity = int(input("Enter the quantity purchased: "))
member_status = input("Are you a loyalty member? (yes/no): ")
# calculations
subtotal = item_price * quantity
tax_amount = subtotal * tax_rate
total_cost = subtotal + tax_amount
# checks for free bag and discount
gets_free_bag = quantity >= free_bag_limit
is_member = member_status.lower() == "yes"
gets_discount = is_member and subtotal >= 20.0

final_total = total_cost - (5.0 * gets_discount)
# print receipt
print("\n--- RECEIPT ---")
print("Store:", store_name)
print("Customer:", first_name)
print("Final Total: $", round(final_total, 2))
print("Free Reusable Bag:", gets_free_bag)
print("Loyalty Discount Applied:", gets_discount)
# payment processing
cash_tendered = float(input("\nEnter cash tendered: "))
is_payment_enough = cash_tendered >= round(final_total, 2)
change_due = cash_tendered - round(final_total, 2)
# print payment information
print("Payment Enough:", is_payment_enough)
print("Change Due: $", round(change_due, 2))

# Inventory update and store status check

starting_stock = 50
remaining_stock = starting_stock - quantity

needs_restock = remaining_stock < 10 or remaining_stock == 0
ready_for_next_customer = is_store_open and remaining_stock > 0

# print manager summary
print("\n--- MANAGER SUMMARY ---")
print("Remaining Stock:", remaining_stock)
print("Needs Restock:", needs_restock)
print("Ready for Next Customer:", ready_for_next_customer)