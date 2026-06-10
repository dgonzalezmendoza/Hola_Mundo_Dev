""" Unpacking """

list1 = [1, 2, 3, 4]
list2 = [6, 7, 8, 9]

print(list1)
print(list2)

new_list = [*list1, 5, *list2, 10, 11, 12]
print(new_list)

point1 = {"x": 5}
point2 = {"y": 8}

new_point = {**point1, **point2, "z": 15}
print(new_point)
