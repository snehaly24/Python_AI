def Area(Radius = 10.5, PI = 3.14): 
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    ans = Area()
    print(ans)

    ans = Area(20.5)
    print(ans)

    ans = Area(20.5, 7.5)
    print(ans)

    ans = Area(PI=7.5,Radius=10.5)
    print(ans)

if __name__ == "__main__":
    main()