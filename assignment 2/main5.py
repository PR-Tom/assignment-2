import math


def calculate_unit_price(diameter_cm, price_usd):
    """
    Calculates the price per SQUARE CENTIMETER of a pizza.
    """

    radius_cm = diameter_cm / 2

    area_cm2 = math.pi * (radius_cm ** 2)

    unit_price = price_usd / area_cm2

    return unit_price


while True:
    print("\n--- New Pizza Comparison (Price per cm²) ---")

    command = input("Press Enter to compare pizzas, or type 'quit' to exit: ")
    if command.lower() == 'quit':
        print("Goodbye!")
        break

    try:

        print("--- Pizza 1 ---")
        d1 = float(input("Enter diameter (cm): "))
        p1 = float(input("Enter price (USD): "))

        print("--- Pizza 2 ---")
        d2 = float(input("Enter diameter (cm): "))
        p2 = float(input("Enter price (USD): "))

        unit_price_1 = calculate_unit_price(d1, p1)
        unit_price_2 = calculate_unit_price(d2, p2)

        print("\n--- Result ---")
        print(f"Pizza 1 unit price: ${unit_price_1:.4f} per sq cm")
        print(f"Pizza 2 unit price: ${unit_price_2:.4f} per sq cm")

        if unit_price_1 < unit_price_2:
            print("Conclusion: Pizza 1 provides better value for money.")
        elif unit_price_2 < unit_price_1:
            print("Conclusion: Pizza 2 provides better value for money.")
        else:
            print("Conclusion: Both pizzas offer the exact same value.")

    except ValueError:
        print("Error: Please enter valid numbers.")
