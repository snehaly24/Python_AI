# write a program which accepts one number and checks it is perfect number or not
# Input: 6
# Output: Perfect Number

def PerfectNumber(Number):
    sum = 1
    for i in range(2,Number):
        if Number % i == 0:
            sum = sum + i

    if sum == Number:
        return True
    else:
        return False
    
def main():
    Number = int(input("Enter the number: "))
    Res = PerfectNumber(Number)
    if Res == True:
        print("It is perfect number")
    else:
        print("It is not a perfect number")

if __name__ == "__main__":
    main()