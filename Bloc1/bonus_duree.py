time = int(input ("Duré en seconds: "))
t1 = time % 3600
sec = t1 % 60 #second
hr = time - t1 
hr = hr // 3600
min = t1 - sec 
min = min // 60
print (hr,":H",min,":M",sec,":s")
