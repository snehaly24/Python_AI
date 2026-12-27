# write a lambda function which accepts two numbers and returns maximum number

Maximum = lambda A, B: A if A >B else B

def main():
    Number_1 = int(input("Enter the first number: "))
    Number_2 = int(input("Enter the second number: "))

    Res = Maximum(Number_1, Number_2)
    print("MAximum number is: ",Res)

if __name__ == "__main__":
    main()