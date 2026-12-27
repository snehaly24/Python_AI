# write a lambda function which accepts two numbers and returns minimum number

MinimumNumber = lambda A, B: A if A < B else  B

def main():
    Number_1 = int(input("Enter first number: "))
    Number_2 = int(input("Enter second number: "))
    
    Res = MinimumNumber(Number_1,Number_2)
    print("Minimum number is: ",Res)

if __name__ == "__main__":
    main()