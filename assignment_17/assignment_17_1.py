""" Create a module named as Arithmetic which contains 4 functions as Add() for addition, 
Sub() for substraction, Mult() for multiplication and Div() for division. 
All functions accepts two parameters as number and perform the operation. 
Write python program which call all the functions from Arithmetic module by accepting the 
parameters from user. """

import Arithmetic as ar

def main():
    try:
        No1 = int(input("Enter the first number: "))
        No2 = int(input("Enter the second number: "))

        Add = ar.Add(No1,No2)
        Sub = ar.Sub(No1,No2)
        Mul = ar.Mul(No1,No2)
        Div = ar.Div(No1,No2)

    except ValueError:
        print("Please enter the integer only...")
    except ZeroDivisionError:
        print("Division by 0 not possible")
    
    else:
        print("Addition is: ",Add)
        print("Substraction is: ",Sub)
        print("Multiplication is:",Mul)
        print("Division is: ",Div)

if __name__ == "__main__":
    main()
    