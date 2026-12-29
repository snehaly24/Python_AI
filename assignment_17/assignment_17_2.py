""" Write a program which accept one number and display below pattern.
Input :  3
* * *
* * *
* * * """

def Display(No):
    for i in range(0,No):
        for j in range(0,No):
            print("*", end=" ")
        print("\n")
        
def main():
    try:
        No = int(input("Enter the number: "))
    except ValueError:
        print("Please enter the integer value...")
    else:
        Display(No)

if __name__ == "__main__":
    main()