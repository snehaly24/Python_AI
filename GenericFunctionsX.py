def Addition(No1,No2):
    Ressult = None
    Ressult = No1 + No2
    return Ressult

def main():
    ans = Addition(10,11)
    print(ans)

    ans = Addition(10.2, 11.5)
    print(ans)

    ans = Addition(10, 11.5)
    print(ans)

    ans = Addition("Jay","Ganesh")
    print(ans)

if __name__ == "__main__":
    main()