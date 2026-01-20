# Break Statements

for i in range(10):
    print(2 * i)
    if i == 9:
        break

print("\n")

for i in range(10):
    if i == 9:
        break
    print(2 * i)

print("\n")

for i in range(10):
    i = i + 1
    print(5 * i)
    if i == 9:
        break

print("\n")

for i in range(10):
    print(5 * (i + 1))
    if i == 9:
        break

print("\n")

for i in range(10):
    i = i + 1
    if i == 9:
        break
    print(5 * i)

print("\n")

for i in range(10):
    if i == 9:
        break
    i = i + 1
    print(5 * i)

print("\n")

for i in range(12):
    if i == 10:
        break
    print("5 x", i + 1, "=", 5 * (i + 1))

print("\n")

for i in range(12):
    print("5 x", i + 1, "=", 5 * (i + 1))
    if i == 10:
        break

print("\n")

for i in range(12):
    print("5 x", i + 1, "=", 5 * i)
    if i == 10:
        break
    i = i + 1

print("\n")

for i in range(12):
    print("5 x", i + 1, "=", 5 * i)
    i = i + 1
    if i == 10:
        break


# Continue Statements

for i in range(12):
    if i == 10:
        print("Skip the iteration😉")
        continue
    print("5 x", i, "=", 5 * i)

print("\n")

k = range(12)
for i in k:
    i = i + 1
    if i == k[10]:
        print("Skip the iteration😉")
        continue
    print("5 x", i, "=", 5 * i)

