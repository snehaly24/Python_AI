# write a program which accepts one number and prints that many numbers in reverse order
# Input: 5
# Output: 5 4 3 2 1

def main():
    Limit = int(input("Enter the number: "))

    print("\nOption 1")
    for i in range(Limit,0,-1):
        print(i,end=" ")

    print("\nOption 2")
    while Limit:
        print(Limit,end=" ")
        Limit = Limit - 1
    
if __name__ == "__main__":
    main()
