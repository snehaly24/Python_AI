def main():
    data = []
    
    size = int(input("Enter the number of elements: "))

    print("Please enter the elements: ")
    for i in range(size):
        No = int(input())
        data.append(No)

    sum = 0
    for x in data:
        sum = sum + x

    print("Summation is: ",sum)

if __name__ == "__main__":
    main()