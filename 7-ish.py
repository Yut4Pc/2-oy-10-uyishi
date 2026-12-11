contacts = ["Ali", "Vali", "Sardor", "Jasur"]

kontakt = input("Kontakt nomini kiriting: ")

if kontakt in contacts:
    print("Kontakt topildi")

    javob = input("Kontaktni o'chirasizmi? (ha/yo'q): ")

    if javob == "ha":
        contacts.remove(kontakt)
        print("Kontakt o'chirildi")
else:
    print("Kontakt topilmadi")

print(contacts)