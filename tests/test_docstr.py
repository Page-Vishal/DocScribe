def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError('Cannot divide by zero')
    return a / b


def modulus(a, b):
    return a % b


def power(a, b):
    return a ** b


def floor_divide(a, b):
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
