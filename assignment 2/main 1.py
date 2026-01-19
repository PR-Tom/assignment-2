def check_zander_limit(length):
    SIZE_LIMIT = 42
    if length < SIZE_LIMIT:
        difference = SIZE_LIMIT - length
        return (f"Release the fish. It is {difference:.1f} cm below the limit.")
    else:
        return "The zander meets the size limit. Good catch!"


while True:

    user_input = input("Enter zander length (or type 'quit' to stop): ")

    if user_input.lower() == 'quit':
        print("Goodbye!")
        break

    try:
        length_float = float(user_input)

        message = check_zander_limit(length_float)
        print(message)
        print("-" * 20)

    except ValueError:
        print("That didn't look like a number. Please try again.")
