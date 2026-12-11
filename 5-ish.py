products = ["Telefon", "Noutbuk", "Planshet", "Televizor"]

mahsulot = input("Mahsulot nomini kiriting: ")

natija = "Mahsulot mavjud" if mahsulot in products else "Mahsulot topilmadi"

print(natija)