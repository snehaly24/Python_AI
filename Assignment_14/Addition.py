# write a lambda function which accepts two numbers and returns addition

Addition = lambda A, B : A + B

def main():
    Number_1 = int(input("Enter the first number: "))
    Number_2 = int(input("Enter the second number: "))
    
    Res = Addition(Number_1,Number_2)
    print("Addition is: ",Res)

if __name__ == "__main__":
    main()