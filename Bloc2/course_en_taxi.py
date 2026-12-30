price = float(input("Prix au compteur: "))
hr = int(input("Heure (0 à 23) :"))

if price < 0 or hr < 0 or hr > 23:
    print("erreur")
elif hr >= 20 or hr <= 5:
    tax = price * 1.5
    print(f"À payer : {tax:.2f} DH")
else:
    print(f"À payer : {price:.2f} DH")
