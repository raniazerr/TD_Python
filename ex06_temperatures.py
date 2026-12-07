saisie = input("Température à convertir (ex. 45F, 102C) : ").strip()
unite = saisie[-1].upper()
temperature = float(saisie[:-1])

if unite == "F":
    resultat = (temperature - 32) * 5 / 9
    print(f"La température en Celsius est de {resultat:g} degrés.")
elif unite == "C":
    resultat = temperature * 9 / 5 + 32
    print(f"La température en Fahrenheit est de {resultat:g} degrés.")
else:
    raise ValueError("L'unité doit être C ou F.")
