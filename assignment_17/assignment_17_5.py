"""
Write a program which accept one number from user and check whether number is prime or not
Input: 5
Output: It is Prime Number
"""

def Prime(No):
    for i in range(2,No):
        if No % i == 0 :
            print("It is not Prime Number")
            return

    print("It is a prime number")


def main():
    print(5*"*","This program will accept the number from user and check it is prime or not",5*"*","\n")
    try:
        No = int(input("Enter the number: "))
    except ValueError:
        print("Please enter the integer only")
    else:
        Prime(No)

if __name__ == "__main__":
    main()