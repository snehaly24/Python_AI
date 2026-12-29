"""
Write a program which accept one number from user and return addition of digits in that number
Input: 5187934
Output: 37
"""

def DigitAddition(No):
    Sum = 0
    while No:
        Sum = Sum + (No % 10)
        No = int(No / 10)
    return Sum

def main():
    print(10*"*","This program return addition of digits in that number",10*"*")
    try:
        No = int(input("Enter the number: "))
    except ValueError:
        print("Please enter the integer only...")
    else:
        Ans = DigitAddition(No)
        print("Addition of digits is: ",Ans)

if __name__ == "__main__":
    main()