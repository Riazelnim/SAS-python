note = float(input("Note sur 20 : "))

if note < 0 or note > 20:
    print("Note invalide")

elif note < 10:
    print("Non admis")

elif note < 12:
    print("Passable")

elif note < 14:
    print("Assez bien")

elif note < 16:
    print("Bien")

else:
    print("Très bien")
