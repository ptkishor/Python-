# What is a String in Python?

# A string is a sequence of characters enclosed within
# single quotes, double quotes, or triple quotes.

from tokenize import String


name = "Prashant"
subject = 'Python'
message = """Welcome to python"""

print(name)
print(subject)
print(message)

print("------String Concatenation------")

first_name = "Prashant"
last_name = "Kishor"

full_name = first_name + " " + last_name
print(full_name)

print("------String Repetition------")

word = "Python"
print(word * 4) 

print("------Finding String Length------")

name = "Prashant"
print(len(name))

print("------String Indexing------")

word = "Python"
print(word[0])  # P
print(word[1])  # y
print(word[2])  # t
print(word[3])  # h
print(word[4])  # o
print(word[5])  # n


print("------String are Immutable------")

name = "Python"
name[0] = "J"  # This will raise an error because strings are immutable
