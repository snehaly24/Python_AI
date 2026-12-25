# write a program which accepts one number and checks whether it is prime or not
# Input: 11
# Output: Prime Number

def PrimeNumber(Number):
    for i in range(2,Number):
        if Number % i == 0:
            print("Number is not prime number")
            return False

    print("Number is prime number")

def main():
    Number = int(input("Enter the number: "))
    PrimeNumber(Number)

if __name__ == "__main__":
    main()