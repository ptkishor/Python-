"""Topic 34: Pass values to functions with positional and default arguments."""

def greet(name, greeting="Hello"):
    """Print a greeting; greeting has a default value."""
    print(greeting + ", " + name + "!")


greet("Asha")                       # name is positional; greeting uses default.
greet("Ben", "Good morning")       # Both values are positional.
greet(name="Chen", greeting="Hi")  # Values are passed by keyword.
