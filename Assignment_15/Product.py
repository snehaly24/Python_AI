# write a lambda function using reduce() which accepts a list of numbers and returns the product of all element
from functools import reduce

ProductOfNumber = lambda No1, No2 : No1 * No2

def main():
    Limit = int(input("Enter the number of elements in list: "))
    List = []

    print("Enter the numbers: ")
    for  i in range(Limit):
        List.append(int(input()))
    print("Input list is: ",List)

    RData = reduce(ProductOfNumber,List)
    print("Output is: ",RData)

if __name__ == "__main__":
    main()