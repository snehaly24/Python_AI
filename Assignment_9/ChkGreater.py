# write a program which contains one function chkGreater() that accepts two numbers and print the greater number
# Input: 10 20
# Output : 20 is greater


def ChkGreater(No1, No2):
    if No1 > No2:
        print(No1,"is greater")
    else:
        print(No2,"is greater")

def main():
    No1 = int(input("Enter first value: "))        
    No2 = int(input("Enter the second value: "))
    ChkGreater(No1,No2)

if __name__ == "__main__":
    main()