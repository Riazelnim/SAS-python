prenumber = float(input("Premier nombre : "))
secnumber = float(input("Deuxième nombre : "))

if prenumber == 0 or secnumber == 0:
    print("Produit nul")
elif (prenumber > 0 and secnumber > 0) or (prenumber < 0 and secnumber < 0):
    print("Produit positif")
else:
    print("Produit négatif")
