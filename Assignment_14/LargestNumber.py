# write a lambda function which accepts three numbers and returns largest number

LargestNumber = lambda A, B, C : A if (A > B and A > C) else B if (B > A and B > C) else C

def main():
    Number_1 = int(input("Enter the First Number: "))
    Number_2 = int(input("Enther the Second Number: "))
    Number_3 = int(input("Enter the Third Number: "))

    Res = LargestNumber(Number_1,Number_2,Number_3)
    print(Res)

if __name__ == "__main__":
    main()