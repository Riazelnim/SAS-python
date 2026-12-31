n = int(input("Départ : "))

if n <= 0:
    print("Erreur : le nombre de départ doit être strictement positif.")
else:
    etapes = 0
    maximum = n

    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        etapes += 1
        if n > maximum:
            maximum = n

    print(f"{etapes} étapes, maximum {maximum}")
