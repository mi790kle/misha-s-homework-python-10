list1 = [1, 2, 3, 4, 5, 6, 7]
list_even = []
list_odd = []
for num in list1:
    if num % 2 == 0:
        list_even.append(num)
    else:
        list_odd.append(num)
print(f"Even numbers {list_even}")
print(f"Odd numbers {list_odd}")