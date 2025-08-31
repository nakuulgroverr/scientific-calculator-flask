import math

# Allowed math functions/constants
allowed_names = {
    k: getattr(math, k) for k in dir(math) if not k.startswith("__")
}

# Override trig functions to accept DEGREES instead of radians
allowed_names.update({
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
})

def evaluate_expression(expr):
    """
    Safely evaluate a mathematical expression using allowed math functions.
    """
    try:
        return eval(expr, {"__builtins__": {}}, allowed_names)
    except Exception as e:
        raise ValueError(f"Invalid expression: {e}")
