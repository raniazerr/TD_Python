precedent, courant = 0, 1

while courant < 50:
    print(courant)
    precedent, courant = courant, precedent + courant
