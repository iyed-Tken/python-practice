def total(expenses):
    return sum(expenses)
expenses= []
while True:
    choice = input("1 adds, 2 displays the total, 0 leaves the loop: ")
    if choice== "1":
        amount=  int(input("Cents:"))
        
        expenses.append(amount)
    elif choice== "2":

        print(total(expenses))
    elif choice== "0":
        break
    else:
        print("an unknown choice")