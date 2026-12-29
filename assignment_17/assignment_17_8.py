"""
Write a program which accept one number and display below pattern
Input: 4
Output:     
1  
1  2  
1  2  3  
1  2  3  4
"""
def Display(No):
    for i in range(1,No+1):
        for j in range(1,i+1):
            print(j,end=" ")
        print("\n")

def main():
    print(10*"*","This program will print the pattern",10*"*")
    try:
        No = int(input("Ther the number: "))
    except ValueError:
        print("Please enter the interger only...")
    else:
        Display(No)

if __name__ == "__main__":
    main()