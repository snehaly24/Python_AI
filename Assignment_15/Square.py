# write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number

Square = lambda X : X * X

def main():
    lst = []
    Limit = int(input("Enter how many number you want in list: "))

    print("Enter the elements: ")
    for i in range(Limit):
        lst.append(int(input()))

    print("Input list: ",lst)

    MData = list(map(Square,lst))
    print("Output list: ",MData)

if __name__ == "__main__":
    main()