# write a lambda function using reduce() which accepts a list of numbers and returns the maximum element

from functools import reduce

Maximum = lambda No1, No2 : No1 if No1 > No2 else No2

def main():
    Limit = int(input("Enther the number of elements in list: "))
    List = []

    print("Enter the numbers: ")
    for i in range(Limit):
        List.append(int(input()))
    print("Input List: ",List)

    RData = reduce(Maximum,List)
    print("Maximum Number is: ",RData)

if __name__ == "__main__":
    main()