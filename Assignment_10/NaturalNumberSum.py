# write a program which accepts one number and prints sum of first N natural numbers
# Input: 5
#Output: 15

def NaturalNumberSum(Number):
    Sum = 0
    for i in range(Number+1):
        Sum = Sum + i

    return Sum

def main():
    Number = int(input("Enter the number: "))
    Sum = NaturalNumberSum(Number)
    print("Sum of natural number is:",Sum)

if __name__ == "__main__":
    main()