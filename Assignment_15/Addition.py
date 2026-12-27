# write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements

from functools import reduce

Addition = lambda No1, No2: No1 + No2

def main():
    Limit = int(input("Enter the number of elements you want is list: "))
    List = []

    print("Enter the numbers: ")
    for i in range(Limit):
        List.append(int(input()))
    print("Input list is: ",List)

    RData = reduce(Addition,List)
    print("Output is: ",RData)

if __name__ == "__main__":
    main()