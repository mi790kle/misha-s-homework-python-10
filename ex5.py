list1 = ["HELLO", "World", "PYTHON", "code"]
list2 = []
for i in list1:
    if i.isupper():
        list2.append(i[::-1])
    else:
        list2.append(i)
print(list2)