def Summation(Values):
    sum = 0
    for x in Values:
        sum = sum + x

    return sum

def main():
    data = []
    
    size = int(input("Enter the number of elements: "))

    print("Please enter the elements: ")
    for i in range(size):
        No = int(input())
        data.append(No)

    Ans = Summation(data)
    print("Summation is : ",Ans)

if __name__ == "__main__":
    main()