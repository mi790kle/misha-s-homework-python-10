list1 = ["Hello", "world", "Python", "java", "Code"]
list2 = []
for i in list1:
    if i.istitle():
        list2.append(i)
print(list2)
