# write a progrm which accepts radius of circle and print area of circle.

def CircleArea(Radius):
    pi=3.14
    return (pi * Radius * Radius)
def main():
    Radius = int(input("Enter the radius: "))
    Res = CircleArea(Radius)
    print("Area of circle: ",Res)

if __name__ == "__main__":
    main()