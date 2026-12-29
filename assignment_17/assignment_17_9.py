"""
Write a program which accept one number and return number of digits in that number
Input: 5187934
Output: 7
"""
def NumberCount(No):
    count = 0
    while No:
        No = int(No / 10)
        count = count + 1
    
    return count

def main():
    print(5*"*","This programm count the digits in that number",5*"*")
    try:
        No = int(input("Enter the number: "))
    except ValueError:
        print("Plese enter the integer only...")
    else:
        count = NumberCount(No)
        print("No of digits: ",count)

if __name__ == "__main__":
    main()