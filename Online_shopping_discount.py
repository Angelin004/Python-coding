def calculate_discount(amount, is_prime):
    discount = 0

    # Base discount
    if amount >= 5000:
        discount = 0.20
    elif amount >= 2000:
        discount = 0.10
    else:
        discount = 0

    # Extra discount for Prime users
    if is_prime:
        discount += 0.05

    # Final calculation
    discount_amount = amount * discount
    final_price = amount - discount_amount

    return discount, discount_amount, final_price


# User input
amount = float(input("Enter total purchase amount: "))
member = input("Are you a Prime member? (yes/no): ").lower()

is_prime = True if member == "yes" else False

# Function call
discount, discount_amount, final_price = calculate_discount(amount, is_prime)

# Output
print("\n----- BILL DETAILS -----")
print(f"Original Amount: ₹{amount}")
print(f"Discount Applied: {discount*100}%")
print(f"Discount Amount: ₹{discount_amount}")
print(f"Final Price: ₹{final_price}")