"""Topic 24: Search a list with in, index(), and count()."""

names = ["Asha", "Ben", "Asha", "Chen"]
target = "Asha"

print("Found?", target in names)
print("Occurrences:", names.count(target))

# Check membership first so index() is only called when the value exists.
if "Chen" in names:
    print("Chen is at index", names.index("Chen"))

missing = "Diya"
if missing not in names:
    print(missing, "is not in the list")
