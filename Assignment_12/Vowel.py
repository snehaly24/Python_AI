# write a program which accepts one character and checks whether it is vowel or constant
# Input: a
# Output: vowel

def VowelConstane(char):
    if char.lower() in ['a','e','i','o','u']:
        print("It is a vowel")
    else:
        print("It is a constant")

def main():
    char = input("Enter the character: ")
    VowelConstane(char)

if __name__ == "__main__":
    main()
