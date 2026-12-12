"""Topic 34: Pass values to functions with positional and default arguments."""

def greet(name):
    print("Hello", name)

greet("Prashant")


def student(name, marks):
    print("Name: ", name)
    print("Marks: ", marks)

student("Prashant", 85)


# 1. Positional Arguments

# Values position ke according assign hoti hain.

def add(a, b):
    print(a + b)

add(40 + 50)


# 2. Keyword Arguments

# Values parameter ke naam ke saath pass karte hain.

def student(name, age):
    print(name, age)

student(age=20, name="Prashant")


# 3. Default Arguments

# Function definition mein parameter ki default value set karte hain.

def greet(name="Student"):
    print("Hello", name)

greet()
greet("Prashant")


# 4. Variable-Length Arguments

# Jab humein pata nahi hota ki kitne arguments pass honge, tab use kar sakte hain.

def total(*numbers):
    print(sum(numbers))

total(10, 20, 30)
