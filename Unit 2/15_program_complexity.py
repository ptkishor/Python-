"""Topic 33: Compare simple linear and nested-loop work."""

values = [4, 7, 2, 9]

# One loop visits each item once: the number of visits grows with list length.
visits = 0
for value in values:
    visits += 1
print("Single-loop visits:", visits, "(linear growth, O(n))")

# A nested loop visits every pair: for n items this is about n * n visits.
pair_visits = 0
for first in values:
    for second in values:
        pair_visits += 1
print("Nested-loop visits:", pair_visits, "(quadratic growth, O(n^2))")

# Big O describes how work grows as input size grows; it is not a time in seconds.
