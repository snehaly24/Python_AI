# write a lambda function which accepts one number and returns true if divisible by 5.

Divisible = lambda Number: Number % 5 == 0

def main():
    Number = int(input("Enter the number: "))
    Res = Divisible(Number)
    print(Res)

if __name__ == "__main__":
    main()