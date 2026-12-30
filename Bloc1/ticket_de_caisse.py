article = input("Article: ")
price = float(input("prix: "))
Qt = int(input("Quantité: "))
remis = float(input("remise :"))
total = price * Qt
Qte = Qt / 100
remise = total * Qte
print (Qt , "x",article)
print (f"prix : {total:.2f}")
print (f"Remise : {remise:.2f}")
print (f"A payer : {total - remise:.2f}")
