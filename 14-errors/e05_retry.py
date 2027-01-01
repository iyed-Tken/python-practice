while True:
    try:
        n = int(input())
    
    except ValueError:
        print("Try again")
        continue
    if n >0:
        print(n)
        break
    
    print("The number must be positive")