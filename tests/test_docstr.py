def add(a, b):
    """
Adds two numbers together.
ARGS:
    a (int or float): The first number.
    b (int or float): The second number.
RETURN:
    int or float: The sum of `a` and `b`.
"""
    return a + b


def subtract(a, b):
    """
Subtracts the second number from the first.
ARGS:
    a (int or float): The minuend.
    b (int or float): The subtrahend.
RETURN:
    int or float: The difference of `a` and `b`.
"""
    return a - b


def multiply(a, b):
    """
Multiplies two numbers together.
ARGS:
    a (int or float): The first number.
    b (int or float): The second number.
RETURN:
    int or float: The product of a and b.
"""
    return a * b


def divide(a, b):
    """
Divides two numbers and returns the quotient.
ARGS:
    a (int or float): The numerator.
    b (int or float): The denominator.
RETURN:
    float: The result of the division.
RAISES:
    ValueError: If the denominator `b` is zero.
"""
    if b == 0:
        raise ValueError('Cannot divide by zero')
    return a / b


def modulus(a, b):
    """
Calculates the modulus (remainder) of two numbers.
ARGS:
    a (int or float): The dividend.
    b (int or float): The divisor.
RETURN:
    int or float: The remainder of `a` divided by `b`.
"""
    return a % b


def power(a, b):
    """
""\"Calculates the result of raising a number to a given power.
ARGS:
    a (int or float): The base number.
    b (int or float): The exponent.
RETURN:
    int or float: The result of `a` raised to the power of `b`.
""\"
"""
    return a ** b


def floor_divide(a, b):
    """
Performs floor division of two numbers, raising a ValueError if the divisor is zero.
ARGS:
    a : The dividend.
    b : The divisor.
RETURN:
    result : The floor division result (a // b).
"""
    if b == 0:
        raise ValueError('Cannot floor divide by zero')
    return a // b


if __name__ == '__main__':
    print('Add: ', add(10, 5))
    print('Subtract: ', subtract(10, 5))
    print('Multiply: ', multiply(10, 5))
    print('Divide: ', divide(10, 5))
    print('Modulus: ', modulus(10, 5))
    print('Power: ', power(2, 3))
    print('Floor Divide: ', floor_divide(10, 5))
