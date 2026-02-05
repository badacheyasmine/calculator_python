x=int(input("Enter the first number:\n"))
y=int(input("Enter the second number:\n"))

op=(input("Enter the operation:\n"))



match op:
    case "+":
        print("The result =",x+y)
    case "-":
        print("The result =",x-y)
    case "*":
        print("The result =",x*y)
    case "/":
        if y!=0:
            print("The result =",x/y)
        elif y==0:
            print("Error")
    case "^":
        if y==0:
            print("The result =",1)
        else:
            print("The result =",pow(y,x))
    case _:
        print("Invalid!")



