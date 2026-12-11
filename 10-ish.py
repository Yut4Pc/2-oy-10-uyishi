tasks = []

while True:
    print("\n1. Vazifa qo'shish")
    print("2. Vazifani o'chirish")
    print("3. Vazifani tekshirish")
    print("4. Vazifalar soni")
    print("5. Ro'yxatni tozalash")
    print("6. Chiqish")

    tanlov = input("Tanlovni kiriting: ")

    if tanlov == "1":
        vazifa = input("Yangi vazifa: ")
        tasks.append(vazifa)
        print("Vazifa qo'shildi")

    elif tanlov == "2":
        vazifa = input("O'chiriladigan vazifa: ")

        if vazifa in tasks:
            tasks.remove(vazifa)
            print("Vazifa o'chirildi")
        else:
            print("Bunday vazifa yo'q")

    elif tanlov == "3":
        vazifa = input("Tekshiriladigan vazifa: ")

        if vazifa in tasks:
            print("Vazifa ro'yxatda bor")
        else:
            print("Vazifa ro'yxatda yo'q")

    elif tanlov == "4":
        print("Vazifalar soni:", len(tasks))

    elif tanlov == "5":
        tasks.clear()
        print("Ro'yxat tozalandi")

    elif tanlov == "6":
        print("Dastur tugadi")
        break

    else:
        print("Noto'g'ri tanlov")

    print("Vazifalar:", tasks)