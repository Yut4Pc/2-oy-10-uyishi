results = [45, 78, 90, 35, 60]

ball = int(input("Imtihon balini kiriting: "))

if ball >= 60:
    print("Imtihondan o'tdi")
else:
    print("Imtihondan o'tmadi")

results.append(ball)
results.sort()

print(results)