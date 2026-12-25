# write a program which accepts one number and prints sum of digits
# Input: 123
# Output: 6

def SumOfDigits(Number):
    Sum = 0
    while Number:
        Sum = Sum + (Number % 10)
        Number = int(Number / 10)
        print("Number: ",Number, "Sum: ",Sum)

def main():
    Number = int(input("Enter the number: "))
    SumOfDigits(Number)

if __name__ == "__main__":
    main()