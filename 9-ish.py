books = ["Python", "Java", "C++", "JavaScript"]

kitob = input("Kitob nomini kiriting: ")

if kitob in books:
    print("Kitob mavjud")
else:
    books.append(kitob)

books.sort()

print("Kitoblar soni:", len(books))
print(books)