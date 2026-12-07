"""Topic 37: A recursive function calls itself and needs a base case."""

def factorial(number):
    """Return number! for a non-negative integer."""
    if number == 0:                 # Base case: stop recursing.
        return 1
    return number * factorial(number - 1)  # Smaller sub-problem.


print("5! =", factorial(5))

# Without a base case, recursive calls would not know when to stop.
