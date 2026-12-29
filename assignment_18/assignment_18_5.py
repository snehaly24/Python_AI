"""
Write a program which accepts N numbers from user and store it into List. 
Return addition of all prime numbers from that list. Main python file accepts N numbers 
from user and pass each number to ChkPrime() function which is part of our user defined 
module named as MarvellousNum. Name of the function from main python file should be ListPrime()

Input: Number of elements: 11
Input elements: 13 5 45 7 4 56 10 34 2 5 8
Output: 54(13+5+7+2+5)
"""
import MarvellousNum

def ListPrime(Lst):
    sum = 0
    for no in Lst:
        if (MarvellousNum.ChkPrime(no)):
            print(no)
            sum = sum + no
    
    return sum
    
def main():
    print("\n\t\t",10*"*","This program will print the addition of prime Numbers",10*"*")
    try:
        Limit = int(input("Enter the number of elements you want: "))
        Lst =[]

        for i in range(Limit):
            Lst.append(int(input()))
        print("Input List is: ",Lst)
    except ValueError:
        print("Please enter the integers only...")
    else:
        Ans = ListPrime(Lst)
        print("Addition of prime number is: ",Ans)


if __name__ == "__main__":
    main()