# Ticket Price Calculator
# Age- and time-based movie ticket pricing with input validation

# Prompt user for age
age_input = input("Enter your age: ")

# Validate age input
try:
    age = int(age_input)
except ValueError:
    print("Invalid age. Please enter a whole number.")
    exit()

# Prompt user for movie time (24-hour format)
time_input = input("Enter movie time in 24-hour format (e.g., 14.30): ")

# Validate time input
try:
    time = float(time_input)
except ValueError:
    print("Invalid time format. Please enter time like 14.30.")
    exit()

# Determine base ticket price based on age
if age <= 12:
    base_price = 10.99
elif age >= 60:
    base_price = 15.99
else:
    base_price = 18.99

# Apply 15% discount if movie is before 5:00 PM
if time < 17.00:
    discount = base_price * 0.15
else:
    discount = 0.00

discounted_price = base_price - discount

# Calculate 8% tax
tax = discounted_price * 0.08

# Final ticket price
final_price = discounted_price + tax

# Display all pricing details
print(f"\nBase Price: ${base_price:.2f}")
print(f"Discount Applied: ${discount:.2f}")
print(f"Tax: ${tax:.2f}")
print(f"Final Ticket Price: ${final_price:.2f}")