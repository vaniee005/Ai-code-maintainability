
# Sample program for maintainability analysis

def calculate_total(price, quantity):
    """Calculate the total cost of items."""
    total = price * quantity
    return total


def apply_discount(total, discount):
    """Apply discount to the total amount."""
    final_amount = total - (total * discount / 100)
    return final_amount


def display_result(amount):
    """Display the final amount."""
    print("Final Amount:", amount)


price = 500
quantity = 2
discount = 10

total = calculate_total(price, quantity)
final_amount = apply_discount(total, discount)
display_result(final_amount)

