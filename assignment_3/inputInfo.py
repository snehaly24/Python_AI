from sys import getsizeof


def main():
    user_input = input("Provide some input:")
    print("Input from user: ",user_input)
    print("Data type of input is: ",type(user_input))
    print("Memory Address of input is: ",id(user_input))
    print("Size in bytes of input is: ",getsizeof(user_input))

if __name__ == "__main__":
    main()