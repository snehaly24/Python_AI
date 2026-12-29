"""
Write a program which accept one number from user and return addition of its factors
Input: 12
Output: 16  (1+2+3+4+6)
"""

def Factorial(No):
    Res = 0

    for i in range(1,No):
        if No % i == 0:
            Res = Res + i

    return Res

def main():
    print(5*"*","This program return addition of its factors",5*"*")
    try:
        No = int(input("Enter the number to find the factorial: "))
    
    except ValueError:
        print("Please enter the interger only..")
    else:
        Res = Factorial(No)
        print("Factorial is",Res)

if __name__ == "__main__":
    main()