# write a lambda function using filter() which accepts a list of numbers and returns list of numbers divisible by both 3 and 5

Divisible = lambda No : (No % 3 == 0) and (No % 5 == 0)
def main():
    Limit = int(input("Enter the number of elements you want: "))
    List = []

    print("Enther the number: ")
    for i in range(Limit):
        List.append(int(input()))
    print("Input List is: ",List)

    FData = list(filter(Divisible,List))
    print("Output Data is: ",FData)

if __name__ == "__main__":
    main()