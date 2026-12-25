# write a program which accepts one number and prints that many numbers starting from 1
# Input: 5
# Output: 1 2 3 4 5

def main():
    Limit = int(input("Enter the limit: "))

    print("Option 1: ")
    for i in range(1,Limit+1):
        print(i,end=" ")

    print("\n\nOption 2: ")
    i = 1
    while Limit:
        print(i,end=" ")
        Limit = Limit - 1
        i = i + 1

if __name__ == "__main__":
    main()