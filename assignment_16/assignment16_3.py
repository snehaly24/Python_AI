# Write a program which contains one function named as Add() which accept two numbers from user and return addition of that two numbers

def Add(Number_1, Number_2):
    return Number_1 + Number_2

def main():
    try:
        Number_1 = int(input("Enter First Number: "))
        Number_2 = int(input("Enter Second Number: "))
    except ValueError:
        print("Please enter numbers only")
    else:
        Ans = Add(Number_1,Number_2)
        print("Addition is: ",Ans)
        
if __name__ == "__main__":
    main()