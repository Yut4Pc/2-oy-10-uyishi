numbers = []

son1 = int(input("Birinchi sonni kiriting: "))
son2 = int(input("Ikkinchi sonni kiriting: "))

numbers.append(son1)
numbers.append(son2)

katta = son1 if son1 > son2 else son2

print("Eng katta son:", katta)
print(numbers)