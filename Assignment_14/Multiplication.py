# write a lambda function which accepts two numbers and returns multiplication

Multiplication = lambda A, B : A * B

def main():
    Number_1 = int(input("Enter the first number: "))
    Number_2 = int(input("Enter the second number: "))

    Res = Multiplication(Number_1,Number_2)
    print(Res)

if __name__ == "__main__":
    main()