# write a program which accepts one number and prints counts of digits in that number
# Input: 7521
# Output: 4

def NumberOfDigits_1(Number):
    print("Number of digits in number: ",len(str(Number)))

def NumberOfDigits_2(Number):
    Count = 0
    for char in str(Number):
        Count = Count + 1
    print("Number of digits in number: ",Count)

def NumberOfDigits_3(Number):
    Count = 1
    TempNumber = Number

    while TempNumber > 10:
        Count = Count + 1
        TempNumber = int(TempNumber / 10)

    print("Number of digits in number: ",Count)

def main():
    Number = int(input("Enter the number: "))
    NumberOfDigits_1(Number)
    NumberOfDigits_2(Number)
    NumberOfDigits_3(Number)

if __name__ == "__main__":
    main()