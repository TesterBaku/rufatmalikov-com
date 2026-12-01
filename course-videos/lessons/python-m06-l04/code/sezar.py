elifba = "abcdefghijklmnopqrstuvwxyz"
soz = input("Şifrələnəcək söz (kiçik latın hərfləri): ")
sifre = ""
for herf in soz:
    yer = elifba.index(herf)
    sifre = sifre + elifba[(yer + 1) % 26]
print(sifre)
