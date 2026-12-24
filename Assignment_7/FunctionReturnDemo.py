def make_multiplier(factor):
    print("Inside make factor: ",factor)

    def multiply(number):
        print("Inside multiply factor & number: ",factor,number)
        return number * factor
    return multiply
    print("after end")

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # Output: 10
print(triple(5))  # Output: 15