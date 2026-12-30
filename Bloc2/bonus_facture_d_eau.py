volume = float(input("Volume en m³ : "))

level1 = 2
level2 = 5
level3 = 8

if volume < 0:
    print("Erreur : le volume ne peut pas être négatif.")
else:
    if volume <= 6:
        total = volume * level1
    elif volume <= 20:
        total = 6 * level1 + (volume - 6) * level2
    else:
        total = 6 * level1 + 14 * level2 + (volume - 20) * level3

    print(f"À payer : {total:.2f} DH")