"""
Write a program which accepts N numbers from user and store it into List. 
Accept one another number from user and return frequency of that number from List

Input: Number of elements: 11
Input elements: 13 5 45 7 4 56 5 34 2 5 65
Element to search: 5
Output: 3
"""
def Frequency(Lst, No):
    count = 0
    for i in range(len(Lst)):
        if Lst[i] == No:
            count = count + 1

    return count

def main():
    print("\n\t\t",10*"*","This program will return the frequency of number from list",10*"*")
    try:
        Limit = int(input("Enter the number of elements you want: "))
        Lst = []

        for i in range(Limit):
            Lst.append(int(input()))
        print("Input List is: ",Lst)

        No = int(input("Enter the number you want to serch in list: "))

    except ValueError:
        print("Please enter the integers only...")
    else:
        Ans = Frequency(Lst, No)
        print("Frequency of",No,"is: ",Ans)
if __name__ == "__main__":
    main()