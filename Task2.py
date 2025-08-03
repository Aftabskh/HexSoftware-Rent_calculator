# Rent Calculator

# Step 1: Define the variables
monthly_rent = float(input("Enter the monthly rent amount: ₹"))
number_of_months = int(input("Enter the number of months: "))
maintenance_fee = float(input("Enter the monthly maintenance fee (₹): "))
other_charges = float(input("Enter any other fixed monthly charges (₹): "))

# Step 2: Calculate total cost
total_rent = (monthly_rent + maintenance_fee + other_charges) * number_of_months

# Step 3: Display result
print("\n----- Rent Summary -----")
print(f"Monthly Rent: ₹{monthly_rent}")
print(f"Maintenance Fee: ₹{maintenance_fee}")
print(f"Other Charges: ₹{other_charges}")
print(f"Duration: {number_of_months} months")
print(f"Total Rent to be Paid: ₹{total_rent}")

