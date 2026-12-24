def Summation(Values):
    print("Values from summation function: ",Values)

def main():
    data = []
    
    size = int(input("Enter the number of elements: "))

    print("Please enter the elements: ")
    for i in range(size):
        No = int(input())
        data.append(No)

    
    Summation(data)

if __name__ == "__main__":
    main()