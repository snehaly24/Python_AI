# write a program which accepts one number and prints square of that number
# Input: 5
# Output: 25
def square(No):
    print("Square of",No,"is: ",No * No)

def main():
    Number = int(input("Enter the number: "))
    square(Number)

if __name__ == "__main__":
    main()