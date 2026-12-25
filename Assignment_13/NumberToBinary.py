# write a program which accepts one number and prints binary equivalen

def IntToBinary(Number):
    binary = ""
    
    while Number:
        if Number % 2 == 0:
            binary = "0"+binary
        else:
            binary = "1"+binary

        Number = int(Number / 2)

    print("Binary is:",binary)

def main():
    Number = int(input("Enter the number: "))
    IntToBinary(Number)

if __name__ == "__main__":
    main()