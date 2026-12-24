# write a program which accepts one number and prints all odd numbers till that number

def OddNumber(Number):
    for i in range(Number+1):
        if i % 2 != 0:
            print(i, end=" ")


def main():
    Number = int(input("Enter the number: "))
    OddNumber(Number)

if __name__ == "__main__":
    main()