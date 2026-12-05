choice = ""

while choice != "0":
    print("=== calculator ===")
    print("1. Add")
    print("2. Subtract")
    print("3. multiply")
    print("4. Divide")
    print("0. Exit")
    choice = input("choose an option: ")
    
    if choice == "0":
        print("goodbye!")
    elif choice == "1":
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        print("Result:", num1 + num2)
    elif choice == "2":
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        print("Result:", num1 - num2)
        input("Appuie sur Entrée pour continuer...")
    elif choice == "3":
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        print("Result:", num1 * num2)
    elif choice == "4":
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        if num2 == 0:
            print("Error: cannot divide by zero")
        else:
            print("Result:", num1 / num2)
    else:
        print("Unknown option")
   
  
  
   


