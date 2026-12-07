nombres = (1, 2, 3, 4, 5, 6, 7, 8, 9)

pairs = sum(1 for nombre in nombres if nombre % 2 == 0)
impairs = len(nombres) - pairs

print(f"Nombre de nombres pairs : {pairs}")
print(f"Nombre de nombres impairs : {impairs}")
