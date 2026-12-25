# write a program which acceppts two numbers and prints addition, subtraction, multiplication,and division.

def Addition(No1,No2):
    return No1 + No2

def Subtraction(No1,No2):
    return No1 - No2

def Multiplication(No1,No2):
    return No1 * No2

def Division(No1,No2):
    return No1 / No2

def main():
    No1 = int(input("Enter the first number: "))
    No2 = int(input("Enter the second number: "))
    Add = Addition(No1,No2) 
    Sub = Subtraction(No1,No2) 
    Mul = Multiplication(No1,No2) 
    Div = Division(No1,No2) 

    print("Addition is: ",Add)
    print("Subtraction is: ",Sub)
    print("Multiplication is: ",Mul)
    print("Division is: ",Div)

if __name__ == "__main__":
    main()