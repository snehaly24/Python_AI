def Area( PI = 3.14, Radius):  # Error (Default argument should be last)
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    ans = Area(10.5)
    print(ans)

    ans = Area(10.5, 7.5)
    print(ans)

    ans = Area(PI=7.5,Radius=10.5)
    print(ans)

if __name__ == "__main__":
    main()