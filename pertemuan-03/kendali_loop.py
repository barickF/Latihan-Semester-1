print("Dengan break saat i == 6:")

for i in range(1,11):
    if i == 6:
        break
    print(i, end=" ")

print()

print("Dengan continue untuk bilangan genap:")

for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i, end=" ")