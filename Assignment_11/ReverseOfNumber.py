# write a program which accepts one number and prints reverse of that number.
# Input: 123
# Output: 321

def ReverseNumber(Number):
    NewNumber = 0

    while Number:
        NewNumber = (NewNumber * 10) + (Number % 10)
        Number = int(Number / 10)
    
    print("Reverse Number: ",NewNumber)


def main():
    Number = int(input("Enter the number: "))
    ReverseNumber(Number)
    
if __name__ == "__main__":
    main()