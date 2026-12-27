

items = ["pineapple","mango","banana"]
print(items)

print(len(items))
items.append("kivi")
print(items)
items [1] = "apple"
print(items)
items.insert(1,"badam")
print(items)
more = ["kunal","Tushar","Sahil"]
items.extend(more)
print(items)
items.remove("kunal")
print(items)
items.pop()
print(items)
items.pop(5)
print(items)
count = items.count("badam")
print(count)


num = [2,10,5,25,15,50]
num.sort()
print(num)
num.sort(reverse=True)
print(num)