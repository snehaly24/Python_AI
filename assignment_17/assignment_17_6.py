"""
Write a program which accept one number and display below pattern
Input: 5
Output:     
* * * * *
* * * *
* * *
* *
* 
"""

def Display(No):
    for i in range(0,No):
        for j in range(0,No-i):
            print("*",end=" ")
        print("\n")

def main():
    print(5*"*", "This program prints the patter",5*"*")
    try:
        No = int(input("Enter the number: "))
    except ValueError:
        print("Please enter the integer only...")
    else:
        Display(No)

if __name__ == "__main__":
    main()
