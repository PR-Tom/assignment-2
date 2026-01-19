def check_hemoglobin():
    while True:
        sex_input = input(
            "Enter biological sex (female/male) or 'quit' to stop: ").strip().lower()

        if sex_input == 'quit':
            print("Goodbye!")
            break

        if sex_input not in ['female', 'male']:
            print("Invalid input. Please enter 'female' or 'male'.")
            print("---")
            continue

        try:

            hg_value = float(input("Enter hemoglobin value (g/l): "))

            if sex_input == 'female':

                if hg_value < 117:
                    print("Result: Low hemoglobin value.")
                elif hg_value <= 155:
                    print("Result: Normal hemoglobin value.")
                else:
                    print("Result: High hemoglobin value.")

            elif sex_input == 'male':
                if hg_value < 134:
                    print("Result: Low hemoglobin value.")
                elif hg_value <= 167:
                    print("Result: Normal hemoglobin value.")
                else:
                    print("Result: High hemoglobin value.")

            print("---")

        except ValueError:
            print("Invalid hemoglobin value. Please enter a number.")
            print("---")


check_hemoglobin()
