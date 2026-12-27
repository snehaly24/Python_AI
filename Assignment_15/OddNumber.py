# write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers
OddNumber = lambda No : No % 2 != 0

def main():
    Limit = int(input("Enter how many number you want in list: "))
    Lst = []

    print("Enter the numbers: ")
    for i in range(Limit):
        Lst.append(int(input()))

    print("Input list is: ",Lst)

    Result = list(filter(OddNumber,Lst))
    print("Output List: ",Result)

if __name__ == "__main__":
    main()
