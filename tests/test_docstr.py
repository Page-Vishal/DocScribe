# math_operations.py

def add(a, b):
    """Return the sum of a and b."""
    return a + b

def subtract(a, b):
    """Return the difference of a and b."""
    return a - b

def multiply(a, b):
    """Return the product of a and b."""
    return a * b

def divide(a, b):
    """Return the division of a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def modulus(a, b):
    """Return the modulus of a by b."""
    return a % b

def power(a, b):
    """Return a raised to the power of b."""
    return a ** b

def floor_divide(a, b):
    """Return the floor division of a by b."""
    if b == 0:
        raise ValueError("Cannot floor divide by zero")
    return a // b

if __name__ == "__main__":
    # Example Usage
    print("Add: ", add(10, 5))
    print("Subtract: ", subtract(10, 5))
    print("Multiply: ", multiply(10, 5))
    print("Divide: ", divide(10, 5))
    print("Modulus: ", modulus(10, 5))
    print("Power: ", power(2, 3))
    print("Floor Divide: ", floor_divide(10, 5))
