# Small business sales calculator

# Enter product details
def sales_calculation():
    product_name = input("Enter product name: ")

    while True:
        try:
            product_quantity = int(input("Enter quantity sold: "))
            if product_quantity < 0:
                print("INVALID INPUT: Product quantity must be a positive whole number.")
            else:
                break
        except ValueError:
            print("Invalid INVALID: Product quantity must be a positive whole number.")

    while True:
        try:
            cost_price = float(input("Enter the unit cost price of the product: "))
            if cost_price < 0:
                print("INVALID INPUT: Cost price must be a positive value.")
            else:
                break
        except ValueError:
            print("Invalid input: cost price must be a positive value:")            
    
    while True:
        try:
            selling_price = float(input("Enter the unit selling price of the product: "))
            if selling_price < 0:
                print("INVALID INPUT: Selling price must be a positive value.")
            else:
                break
        except ValueError:
            print("Invalid INPUT: Selling price must be a positive value")
            
    total_cost = product_quantity * cost_price
    total_revenue = product_quantity * selling_price
    gross_profit = total_revenue - total_cost

# Discount calculation

    while True:
        try:
            discount_amount = float(input("Enter amount discounted: "))
            if discount_amount < 0:
                print("INVALID INPUT: Amount discounted must be a positive value.")
            else:
                break
        except ValueError:
            print("Invalid input: Amount discount must be a positive value:")     

# sales calculation
    net_revenue = total_revenue - discount_amount
    net_profit = net_revenue - total_cost

# Print Sales Report
    print("=" * 70)
    print("\t\t\t Small Business Sales Calculation")
    print("=" * 70)
    print(f"Product Name: {product_name}")
    print(f"Product Quantity: {product_quantity}")
    print(f"Total Cost: Le {total_cost}")
    print(f"Total Revenue: Le {total_revenue}")
    print(f"Net Revenue: Le {net_revenue}")
    print(f"Discount Amount: Le {discount_amount}")
    print(f"Net Profit: Le {net_profit}")

    return (product_name, product_quantity, cost_price, selling_price, total_cost, total_revenue, gross_profit, discount_amount, net_revenue,net_profit)

# Calculate Operational Expenses
def operational_expenses():
    print("Enter cost of operational expenses (if any / 0 if none)")

    labor = float(input("Labor cost: "))
    transport = float(input("Transport cost: "))
    rent = float(input("Rent: "))
    electricity = float(input("Electricity: "))
    tax = float(input("Tax: "))
    other = float(input("Other expenses: "))

    total_expenses = labor + transport + rent + electricity + tax + other

    return total_expenses


print("=" * 70)
print("\t\t Small Business Sales Calculation Record")
print("=" * 70)

(product_name, product_quantity, cost_price, selling_price, total_cost, total_revenue, gross_profit, discount_amount, net_revenue, net_profit) = sales_calculation()

total_expenses = operational_expenses()
#Final Calculation
final_profit = net_revenue - total_expenses

print("=" * 70)
print("Small Business Sales Report")
print("=" * 70)
print(f"Total Business Revenue: Le {net_revenue}")
print(f"Total Operating Expenses: Le {total_expenses}")
print(f"Total Business Profit: Le {final_profit}")

print("Thank you fpr using the sales calculator!!!")