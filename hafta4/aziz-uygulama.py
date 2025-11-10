import random
ogrenciler={
    "Arda":{
        "Not1": random.randint(0,101),
        "Not2": random.randint(0,101),
        "Geç Kalınan Gün": random.randint(0, 10)
    },
    "Buket":{
        "Not1": random.randint(0,101),
        "Not2": random.randint(0,101),
        "Geç Kalınan Gün" : random.randint(0, 10)
    }
}
a = 0
while a == 0:
    print("(1)Öğrenci Listele")
    print("(2)Öğrenci Ekle")
    print("(3)Öğrenci Geç Kalma Durumlarını Göster")
    print("(4)Öğrenci Sil")
    print("(5)Öğrenci Ortalama Göster")
    print("(-1)Çıkış Yap")
    komut = int(input("Komut Giriniz:"))
    if(komut == 1):
        print(ogrenciler)
    elif(komut == 2):
        eklenecekogrenci = input("Eklenecek Öğrencinin Adını Yazın:")
        ogrenciler.update({eklenecekogrenci : {"Not1": random.randint(0, 101), "Not2": random.randint(0,101) ,"Geç Kalınan Gün" : random.randint(0, 10)}})
    elif(komut == 3):
        for i in ogrenciler:
            print(i,ogrenciler[i]["Geç Kalınan Gün"])
    elif(komut == 4):
        for i in ogrenciler:
            print(i, ogrenciler[i])
        silinecekogrenci = input("Silinecek Öğrencinin Adını Yazın:")
        ogrenciler.pop(silinecekogrenci)
    elif(komut == 5):
        for i in ogrenciler:
            print(i, (ogrenciler[i]["Not1"] + ogrenciler[i]["Not2"]) / 2)
    elif(komut == -1):
        a = 1