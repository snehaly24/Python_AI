# write a lambda function which accepts one number and returns True if number is odd otherwise False

OddNumner = lambda Number : Number % 2 != 0
def main():
    Number = int(input("Enter the Number: "))
    Res = OddNumner(Number)
    print(Res)

if __name__ == "__main__":
    main()