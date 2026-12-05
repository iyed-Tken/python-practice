choice = ""

while choice != "0":
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("0. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "0":
        print("Goodbye")
    elif choice in ("1", "2", "3", "4"):
        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))

        if choice == "1":
            print("Result:", a + b)
        elif choice == "2":
            print("Result:", a - b)
        elif choice == "3":
            print("Result:", a * b)
        elif choice == "4":
            if b == 0:
                print("Cannot divide by zero")
            else:
                print("Result:", a / b)
    else:
        print("Unknown option")