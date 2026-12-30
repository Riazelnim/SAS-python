hauteur = int(input("Hauteur : "))

if hauteur <= 0:
    print("Erreur : la hauteur doit être strictement positive.")
else:
    for ligne in range(1, hauteur + 1):
        espaces = " " * (hauteur - ligne)
        etoiles = "*" * (2 * ligne - 1)
        print(espaces + etoiles)
