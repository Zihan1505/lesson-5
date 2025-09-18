print("=== Welcome to Online Shopping Store ===")

# Input purchase amount
amount = float(input("Enter your total purchase amount: "))

# Input membership type
print("\nMembership Types:")
print("1. Silver")
print("2. Gold")
print("3. Platinum")

membership = input("Enter your membership type (Silver/Gold/Platinum): ").lower()

# Nested If for discount calculation
if amount >= 1000:  # purchase limit
    if membership == "silver":
        if amount >= 5000:
            discount = 0.10
        else:
            discount = 0.05
    elif membership == "gold":
        if amount >= 5000:
            discount = 0.15
        else:
            discount = 0.10
    elif membership == "platinum":
        if amount >= 5000:
            discount = 0.20
        else:
            discount = 0.15
    else:
        discount = 0.0
        print("Invalid membership type. No discount applied.")

    # Final price
    final_price = amount - (amount * discount)
    print("\nOriginal Amount:", amount)
    print("Discount Applied:", (discount * 100))
    print("Final Price to Pay: ₹",final_price)

else:
    print("\n❌ Purchase below ₹1000 — No discount available.")
