# write a program which accepts one number and prints multiplication table of that number
# Input: 4
#output: 4 8 12 16 20 24 28 32 36 40

def MultiplicationTable(Number):
    for i in range(1,11):
        print(Number * i,end= " ")

def main():
    Number = int(input("Enter the number: "))
    MultiplicationTable(Number)

if __name__ == "__main__":
    main()