# Write a program which contains one function that accept one number from user and returns true if number is divisible by 5 otherwise return false.

def Divisible(Number):
    if Number % 5 == 0:
        return True
    else:
        return False
    
def main():
    try:
        Number = int(input("Enter the number: "))
    except ValueError:
        print("Please enther the integer only..")
    else:
        Ans = Divisible(Number)
        print(Ans)

if __name__ == "__main__":
    main()