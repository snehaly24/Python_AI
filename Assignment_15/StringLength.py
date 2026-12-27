# write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5

StringLen = lambda str : len(str) > 5

def main():
    Limit = int(input("Enter the number of elements in list: "))
    List = []

    print("Enter the string: ")
    for i in range(Limit):
        List.append(input())
    print("Input string is: ",List)

    FData = list(filter(StringLen,List))
    print("Output list is: ",FData)
    
if __name__ == "__main__":
    main()
