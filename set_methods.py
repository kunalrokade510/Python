items = {"Apple", "Banana"}
items.add("Orange")
print(items)

items.update(["Kivi", "Pineapple"])
print(items)

items.remove("Orange")
print(items)

items.discard("Banana")

a = items.pop()
print(items)

print(len(items))

items.clear()
print(items)