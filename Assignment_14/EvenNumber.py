# write a lambda function which accepts one number and returns True if number is even otherwise False

EvenNumber = lambda Number : Number % 2 == 0

def main():
    Number = int(input("Enter the number: "))
    Res = EvenNumber(Number)
    print(Res)

if __name__ == "__main__":
    main()