value = eval(input("Enter a number: "))
choice: int = 1
operations: tuple = (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15)
memory = None

print("\nOPERATIONS")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
print("5.Square")
print("6.Square root")
print("7.Reciprocal")
print("8.Negate")
print("9.Memory Store")
print("10.Memory Add")
print("11.Memory Subtract")
print("12.Memory Recall")
print("13.Memory Clear")
print("14.Clear All")
print("15.Quit")

while choice in operations:
    
    choice = eval(input("\nChoose an operation: "))
    while isinstance(choice,int) == False or choice not in operations:
        choice = eval(input("\nChoose a valid operation"))

    if choice == 1:
        add = eval(input("Enter a number to add: "))
        value += add

    elif choice == 2:
        sub = eval(input("Enter a number to subtract: "))
        value -= sub

    elif choice == 3:
        mult = eval(input("Enter a number to multiply with: "))
        value *= mult

    elif choice == 4:
        div = eval(input("Enter a number to divide with: "))
        value /= div

    elif choice == 5:
        value *= value

    elif choice == 6:
        value = value**0.5

    elif choice == 7:
        value = 1/value

    elif choice == 8:
        value *= -1

    elif choice == 9:
        memory = value
        value = eval(input("Enter a number: "))
        print("")

    elif choice == 10:
        value += memory
        memory = None

    elif choice == 11:
        value -= memory
        memory = None

    elif choice == 12:
        if memory == None:
            print("Memory is empty")
        else:
            value = memory
            memory = None
            
    elif choice == 13:
        memory = None
        print("Memory cleared")

    elif choice == 14:
        value = eval(input("Enter a number:"))
        memory = None
        
    else:
        print("Exitting Program")
        break

    if choice not in (9,13,14):
        print(value)
    
