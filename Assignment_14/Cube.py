# write a lambda function which accepts one number and returns cube of that number

Cube = lambda No : No * No * No

def main():
    Number = int(input("Enter the number: "))
    Res = Cube(Number)
    print("Cube of ",Number,"is: ",Res)
    
if __name__ == "__main__":
    main()