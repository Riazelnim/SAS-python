price = int(input("Monnaie à rendre :"))
khedra = price // 50
rest = price % 50
zerga = rest // 20
rest = rest % 20
hemra = rest // 10
rest = rest % 10
khemsa = rest // 5
rest = rest % 5
two = rest // 2
rest = rest % 2
one = rest // 1
print(f"Billets de 50 : {khedra}")
print(f"Billets de 20 : {zerga}")
print(f"Pièces de 10 : {hemra}")
print(f"Pièces de 5 : {khemsa}")
print(f"Pièces de 2 : {two}")
print(f"Pièces de 1 : {one}")