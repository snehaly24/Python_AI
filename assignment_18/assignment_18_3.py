"""
Write a program which accepts N numbers from user and store it into List. 
Return minimum number from that List

Input: Number of elements: 4
Input elements: 13 5 45 7 
Output: 5
"""

def MinimumNumber(Lst):
    min = Lst[0]

    for i in range(1,len(Lst)):
        if Lst[i] < min:
            min = Lst[i]

    return min

def main():
    print("\n\t\t",10*"*","This program will print the minimum number from the list",10*"*")
    try:
        Limit = int(input("Enter the number of elements you want: "))
        Lst = []

        for i in range(Limit):
            Lst.append(int(input()))
        print("Input List: ",Lst)

    except ValueError:
        print("Please enter the integer only...")
    else:
        Ans = MinimumNumber(Lst)
        print("Minimum number from list is: ",Ans)
if __name__ == "__main__":
    main()