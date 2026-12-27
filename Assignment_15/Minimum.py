# write a lambda function using reduce() which accepts a list of numbers and returns the minimum element

from functools import reduce

MinimumNumber = lambda No1, No2 : No1 if No1 < No2 else No2
def main():
    Limit = int(input("Enther the number of elements you want in list: "))
    List = []

    print("Enter the numbers: ")
    for i in range(Limit):
        List.append(int(input()))
    print("Input List: ",List)

    RData = reduce(MinimumNumber,List)
    print("Minimum number is: ",RData)

if __name__ == "__main__":
    main()