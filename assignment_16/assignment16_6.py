# Write a program which accepts number from user and check whether that number is positive or negative or zero

def NumberChk(Number_1):
    if Number_1 == 0:
        print("Zero")
    elif Number_1 > 0:
        print("Positive")
    else:
        print("Negative")

def main():
    try:
        Number_1 = int(input("Enter the number: "))
    except ValueError:
        print("Please enter the integer only.")
    else:
        NumberChk(Number_1)
        
if __name__ == "__main__":
    main()