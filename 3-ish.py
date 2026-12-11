students = ["Ali", "Vali", "Sardor", "Jasur"]

ism = input("Yangi o'quvchi ismini kiriting: ")

if ism not in students:
    students.append(ism)
else:
    print("Bu o'quvchi ro'yxatda bor")

print(students)