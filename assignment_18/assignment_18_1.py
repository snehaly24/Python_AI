"""
Write a program which accepts N numbers from user and store it into List. 
Return addition of all elements from that List

Input: Number of elements: 6
Input elements: 13 5 45 7 4 56
Output: 130
"""

def Addition(Lst):
    sum = 0
    for no in Lst:
        sum = sum + no
    return sum

def main():
    print("\n\t\t",10*"*","This program print the addition of elements from list",10*"*")
    try:
        Limit = int(input("Enter the number of elements: "))
        Lst = []

        for i in range(Limit):
            Lst.append(int(input()))

    except ValueError:
        print("Please enter the integer elements only...")

    else:
        print("Input List is: ",Lst)
        Ans = Addition(Lst)
        print("Addition is: ",Ans)

if __name__ == "__main__":
    main()