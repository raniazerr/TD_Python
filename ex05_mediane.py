premier = float(input("Premier nombre : "))
deuxieme = float(input("Deuxième nombre : "))
troisieme = float(input("Troisième nombre : "))

mediane = sorted((premier, deuxieme, troisieme))[1]
print("Médiane des trois nombres :")
print(f"{mediane:g}")
