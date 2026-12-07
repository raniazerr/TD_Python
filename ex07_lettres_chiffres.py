chaine = input("Saisissez une chaîne : ")

lettres = sum(1 for caractere in chaine if caractere.isalpha())
chiffres = sum(1 for caractere in chaine if caractere.isdigit())

print(f"Lettres {lettres}")
print(f"Chiffres {chiffres}")
