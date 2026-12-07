"""Topic 35: Return a result so another part of the program can use it."""

def rectangle_area(length, width):
    """Return the area; print() is left to the caller."""
    return length * width


area = rectangle_area(6, 4)
print("Area:", area)

# A returned value can be stored, combined, or passed to another function.
double_area = area * 2
print("Double the area:", double_area)
