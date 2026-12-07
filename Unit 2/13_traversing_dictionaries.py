"""Topic 31: Traverse dictionary keys, values, and key-value pairs."""

prices = {"apple": 30, "banana": 12, "orange": 25}

print("Keys:")
for item in prices:
    print(item)

print("Values:")
for price in prices.values():
    print(price)

print("Items:")
for item, price in prices.items():
    print(item, "costs", price)
