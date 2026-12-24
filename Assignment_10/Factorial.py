# write a program which accepts one number and prints factorial of that number
# Input: 5
#Output: 120

def Factorial(Number):
    Result = 1
    for i in range(1,Number+1):
        Result = Result * i

    return Result

def main():
    Number = int(input("Enter the number: "))
    Result = Factorial(Number)
    print("Factorail of ",Number,"is :",Result)

if __name__ == "__main__":
    main()
