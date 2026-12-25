# write a program which accepts one number and checks whether it is palindrom or not
# Input: 121
# Output: palindrom

def Palindrome(Number):
    NewNumber = 0
    TempNumber = Number

    while TempNumber:
        NewNumber = (NewNumber * 10) + (TempNumber % 10)
        TempNumber = int(TempNumber / 10)
        
    if (NewNumber == Number):
        print(Number,"is Palindrom")
    else:
        print(Number,"is Not Palindrom")


    
def main():
    Number = int(input("Enter the number: "))
    Palindrome(Number)

if __name__ == "__main__":
    main()