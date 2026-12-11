fruits = ["Olma", "Banan", "Uzum", "Anor"]

meva = input("Meva nomini kiriting: ")

if meva in fruits:
    fruits.remove(meva)
else:
    print("Bunday meva mavjud emas")

print(fruits)