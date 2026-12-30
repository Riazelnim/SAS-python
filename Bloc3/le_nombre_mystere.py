secret = 37
number = int(input("Ton nombre :"))
test = 1

while secret != number:
    if secret < number:
        print("Trop grand")
    else:
        print("Trop petit")
    number = int(input("Ton nombre :"))
    test = test + 1

print("Bravo, trouvé en", test, "essais")