def factorielle(n):
    resultat = 1
    for i in range(1, n + 1):
        resultat *= i
    return resultat


def est_carre_parfait(nombre):
    if nombre < 0:
        return False
    i = 0
    while i * i < nombre:
        i += 1
    return i * i == nombre


print("factorielle(5) =", factorielle(5))
print("factorielle(0) =", factorielle(0))
print("est_carre_parfait(49) =", est_carre_parfait(49))
print("est_carre_parfait(50) =", est_carre_parfait(50))
print("est_carre_parfait(0) =", est_carre_parfait(0))
