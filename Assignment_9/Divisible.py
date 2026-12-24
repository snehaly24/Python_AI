# write a program which accepts one number and checks whether it is divisible by 3 & 5.
# Input: 15
# Output: Divisible by 3 & 5

def Divisible(Number):
    if Number % 3 == 0 and Number % 5 == 0:
        print(Number,"is divisible by 3 & 5")
    else:
        print(Number,"is not divisible by 3 & 5")

def main():
    Number = int(input("Enter the number: "))
    Divisible(Number)

if __name__ == "__main__":
    main()

