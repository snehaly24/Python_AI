# write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers

EvenNumber = lambda No : No % 2 == 0

def main():
    Limit = int(input("Enter how many number you want in list: "))

    lst = []
    print("Enter the elements:")
    for i in range(Limit):
        lst.append(int(input()))

    print("Input List: ",lst)

    FData = list(filter(EvenNumber, lst))
    print("Filter Data: ",FData)

if __name__ == "__main__":
    main()