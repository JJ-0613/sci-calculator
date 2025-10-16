def get_sum(x: int | float, y: int | float) -> int | float:
    """Returns the sum of two numbers.
    Args:
        x (int | float): The first number.
        y (int | float): The second number.
    
    Returns:
        int | float: The sum of given x, y numbers.
    """
    return x + y

def get_difference(x: int | float, y: int | float) -> int | float:
    """Returns the difference of two numbers.
    Args:
        x (int | float): The first number.
        y (int | float): The second number.
    
    Returns:
        int | float: The difference of given x, y numbers.
    """
    return x - y

def get_product(x: int | float, y: int | float) -> int | float:
    """Returns the product of two numbers.
    Args:
        x (int | float): The first number.
        y (int | float): The second number.
    
    Returns:
        int | float: The product of given x, y numbers.
    """
    return x * y

def get_quotient(x: int | float, y: int | float) -> int | float:
    """Returns the quotient of two numbers.
    Args:
        x (int | float): The first number.
        y (int | float): The second number.
    
    Returns:
        int | float: The quotient of given x, y numbers.
    """
    if y == 0:
        raise ValueError("The divisor 'y' cannot be zero.")
    return x / y