def check_leap_year_loop():
    while True:
        user_input = input("Enter a year (or type 'quit' to stop): ")

        if user_input.lower() == 'quit':
            print("Goodbye!")
            break

        try:
            year = int(user_input)

            if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
                print(f"{year} is a leap year.")
            else:
                print(f"{year} is not a leap year.")

            print("---")

        except ValueError:
            print("Invalid input. Please enter a whole number.")
            print("---")


check_leap_year_loop()
