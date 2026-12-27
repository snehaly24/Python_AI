# write a lambda function which accepts one number and returns square of that number

SquareOfNumber = lambda No: No * No

def main():
    Number = int(input("Enter the number: "))
    Res = SquareOfNumber(Number)
    print("Square of ",Number,"is: ",Res)

if __name__ == "__main__":
    main()