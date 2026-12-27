# write a lambda function using filter() which accepts a list of numbers and returns count of even numbers

Count = 0

EvenNumber = lambda No : No % 2 == 0

def main():
    Limit = int(input("Enther the number of elements you want: "))
    List = []

    print("Enter the numbers: ")
    for i in range(Limit):
        List.append(int(input()))
    print("Input list: ",List)

    FData = list(filter(EvenNumber,List))
    print("Output is: ",len(FData))

if __name__ == "__main__":
    main()