# Write a program which accepts name from user and display length of its name

def Length(Name):
    count = 0
    for i in Name:
        count = count + 1
    
    print(f"Length of {Name} is {count}")
    
def main():
    Name = input("Please enter the name: ")
    Length(Name)    
    
if __name__ == "__main__":
    main()

