# Write a program which contains one function named as ChkNum() which accept one parameter as number. If number is even then it should display "Even number" otherwise display "Odd number" on console.

def ChkNum(Number):
    if Number % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")
def main():
    try:
        Number = int(input("Please enter the number: "))
    except ValueError:
        print("Please enter the interger only..")
    else:
        ChkNum(Number)

if __name__ == "__main__":
    main()