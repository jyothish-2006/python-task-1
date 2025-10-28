X = float(input("Enter the cost price of the scooter (Rs.): "))
Y = float(input("Enter the repair cost (Rs.): "))
Z = float(input("Enter the selling price (Rs.): "))
# Calculate total cost price
cost_price = X + Y
# Ensure selling price is greater than cost price
if Z <= cost_price:
    print("No gain. Selling price must be greater than total cost.")
else:
    gain = Z - cost_price
    gain_percent = (gain / cost_price) * 100
# Display results
    print(f"Total Cost Price = Rs. {cost_price}")
    print(f"Gain = Rs. {gain}")
    print(f"Gain Percent = {gain_percent:.2f}%")
