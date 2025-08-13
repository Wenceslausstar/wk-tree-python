def calculate_discount(price, discount_percent):
    """Calculate final price after applying discount if >= 20%."""
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Prompt user for inputs
try:
    original_price = float(input("Enter the original price: ksh"))
    discount_percentage = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(original_price, discount_percentage)

    # Output result
    if discount_percentage >= 20:
        print(f"Final price after discount: ksh-{final_price:.2f}")
    else:
        print(f"No discount applied. Price remains: ksh-{final_price:.2f}")

except ValueError:
    print("Please enter valid numeric values for price and discount.")
