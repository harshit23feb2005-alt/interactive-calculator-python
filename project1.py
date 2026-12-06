def calculator():
    while True:
        print("\n--- Interactive Calculator ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. KM to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Currency Conversion")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "8":
            print("Thank you for using Calculator!")
            break

        if choice not in ["1", "2", "3", "4", "5", "6", "7"]:
            print("Invalid choice! Try again.")
            continue

        try:
            if choice in ["1", "2", "3", "4"]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == "1":
                    print("Result:", a + b)
                elif choice == "2":
                    print("Result:", a - b)
                elif choice == "3":
                    print("Result:", a * b)
                elif choice == "4":
                    if b == 0:
                        print("Cannot divide by zero!")
                    else:
                        print("Result:", a / b)

            elif choice == "5":
                km = float(input("Enter kilometers: "))
                print("Miles:", km * 0.621371)

            elif choice == "6":
                c = float(input("Enter Celsius: "))
                print("Fahrenheit:", (c * 9/5) + 32)

            elif choice == "7":
                amount = float(input("Enter amount: "))
                rate = float(input("Enter exchange rate: "))
                if rate <= 0:
                    print("Invalid exchange rate!")
                else:
                    print("Converted amount:", amount * rate)

        except ValueError:
            print("Invalid input! Please enter numbers.")


calculator()