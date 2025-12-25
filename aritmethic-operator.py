import math

def main():
    a = int(input("Please input the first number: "))
    b = int(input("Please input the second number: "))
    plus(a, b)
    minus(a, b)
    multiplication(a, b)

def plus(x, y): 
    result_plus = x + y
    print("The plus result is", result_plus)

def minus(x, y):
    result_minus = x - y
    print("The minus result is", result_minus)

def multiplication(x, y):
    result_multiplication = x * y
    print("The multiplication result is", result_multiplication)

main()
