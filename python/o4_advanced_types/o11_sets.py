""" Sets """

pets = {"Doky", "Rocky", "Chispa", "NN", "Chocolate"}
print(pets)
pets.add("Doky")
print(pets)
pets.remove("Chocolate")
print(pets)

new_pets = {"Doky", "Rocky", "Chispa", "NN", "Chocolate"}
print("---")
print(pets)
print(new_pets)
print("---")

print(pets | new_pets)
print(pets & new_pets)
print(pets - new_pets)
print(pets ^ new_pets)
