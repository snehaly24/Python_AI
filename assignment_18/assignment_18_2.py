"""
Write a program which accepts N numbers from user and store it into List. 
Return maximum number from that List

Input: Number of elements: 7
Input elements: 13 5 45 7 4 56 34
Output: 56
"""

def MaximumNo(Lst):
    max = Lst[0]

    for i in range(1,len(Lst)):
        print(Lst[i])
        if Lst[i] > max:
            max = Lst[i]
    return max

def main():
    print("\n\t\t",10*"*","This prgram will return the maximum number from the ",10*"*")
    try:
        Limit = int(input("Enter the number of elements you want: "))
        Lst = []

        for i in range(Limit):
            Lst.append(int(input()))
        print("Input List is: ",Lst)

    except ValueError:
        print("Please enter the interger values only...")
    else:
        Ans = MaximumNo(Lst)
        print("Maximum number from list is: ",Ans)

if __name__ == "__main__":
    main()