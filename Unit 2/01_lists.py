"""Topic 19: Lists — create, inspect, index, and update a list."""

"""
What is a List?
A list is a built-in data structure in Python that is
used to store multiple items in a single variable.

In simple words: 
Jab humein ek variable mein 
multiple values store karni hoti 
hain, tab hum List use karte hain.
"""
#normal variable
student1 = "Prashant"
student2 = "Kundsn"
student3 = "Rahul"

# Using a list to store multiple values
students = [student1, student2, student3]


list_name = [item1, item2, item3, item4, item5]
subjects = ["Python", "Java", "C++", "JavaScript", "HTML"]
marks = [95, 90, 85, 80, 75]

#A list can contain different data types

student_info = ["Prashant", 95, "Python", True]

"""
Accessing List Elements
We access list elements using their index numbers.

Remember: Python indexing starts from 0.
"""

subject = ["Python", "DSA", "OS", "Math"]

print(subject[0])
print(subject[1])
print(subject[2])
print(subject[3])


subjects = ["Python", "DSA", "OS", "Math"]

print(subjects[-1])

my_list = []