# write a program which accepts marks and display grade
# >= 75 -> Distinction
# >= 60 -> First class
# >= 50 -> Second class
# < 50 -> fail

def Grade(Marks):
    if Marks >= 75:
        print("Distinction")
    elif Marks>=60:
        print("First Class")
    elif Marks >= 50:
        print("Second Class")
    else:
        print("Fail")
    
def main():
    Marks = int(input("Enter the marks: "))
    Grade(Marks)

if __name__ == "__main__":
    main()