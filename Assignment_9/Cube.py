# write a program which accepts one number and prints cube of that number

def Cube(Number):
    print("cube of ",Number,"is: ",Number*Number*Number)

def main():
    Number = int(input("Enter the number : "))
    Cube(Number)

if __name__ == "__main__":
    main()