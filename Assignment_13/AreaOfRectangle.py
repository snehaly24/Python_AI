# write a progrm which accepts length and width of rectangle and print area.

def RectangleArea(length,widht):
    return length * widht

def main():
    Length = int(input("Enter the Length: "))
    Width = int(input("Enter the width: "))
    Res = RectangleArea(Length,Width)
    print("Area of rectangle: ",Res)

if __name__ == "__main__":
    main()