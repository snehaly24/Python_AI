"""
Write a program which accept one number from user and return its factorial
Input: 5
Output: 120
"""

def Factorial(No):
    res = 1
    for i in range(1,No+1):
        res = res * i
    return res

def main():
    try:
        No = int(input("Enter the number: "))
    except ValueError:
        print("Please enter the integer only...")
    else:
        res = Factorial(No)
        print(f"Factorial of {No} is {res}")

if __name__ == "__main__":
    main()
