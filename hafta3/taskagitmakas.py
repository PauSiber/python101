import random 

hamleler = ["taş", "Kağıt", "Makas"]
bilgisayar_hamlesi = random.choice(hamleler)

kullanici_hamlesi = input("Hamleni seç (taş,kağıt,makas)").lower
while kullanici_hamlesi not in ["taş", "kağıt", "makas"]:
    kullanici_hamlesi = input("Lütfen geçerli bir hamle giriniz (taş,kağıt,makas): ")

print(f"Bilgisayar hamlesi : {bilgisayar_hamlesi}")

if kullanici_hamlesi == bilgisayar_hamlesi:
    print("Berabere")
elif (kullanici_hamlesi == "taş" and bilgisayar_hamlesi == "kağıt") or (kullanici_hamlesi== "kağıt" and bilgisayar_hamlesi == "makas") or (kullanici_hamlesi == "makas" and bilgisayar_hamlesi == "taş"):
    print("Kaybettiniz")
else:
    print("Kazandınız!!")
