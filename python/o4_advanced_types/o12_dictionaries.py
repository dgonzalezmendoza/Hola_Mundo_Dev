""" Dictionaries """

point = {"x": 2, "y": 5}
print(point)
print(point["x"])
print(point["y"])

point["x"] = 8
print(point)
point["z"] = 15
print(point)

if "z" in point:
    print("z is in point")
    print(point["z"])

print(point.get("z"))
print(point.get("i", 16))

del point["z"]
print(point)

for key, value in point.items():
    print(key, value)

pets = [
    {"id": 1, "name": "Doky"},
    {"id": 2, "name": "Rocky"},
    {"id": 3, "name": "Chispa"},
    {"id": 4, "name": "NN"},
    {"id": 5, "name": "Chocolate"}
]

print(pets)
for pet in pets:
    print(pet.get("name"))
