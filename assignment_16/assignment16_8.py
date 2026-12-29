# Write a program which contains one function named as ChkNum() which accept one parameter as number. If number is even then it should display "Even number" otherwise display "Odd number" on console.

def  Display(Limit):
    for i in range(Limit):
        print("*",end= " ")
    
def main():
    try:
        Limit = int(input("Enter how many * you want: "))
    except ValueError:
        print("Please enter integer only.")
    else:
        Display(Limit)

if __name__ == "__main__":
    main()