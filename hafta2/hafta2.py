liste = [3,5,8,3.5,"melih"]
print(liste)
print(type(liste))

print(liste[3])

liste = list()
liste2 = [1,2,[3,4],[5,6,7],"ali",True,3.5]
print(liste2)

parcalanmis = liste2[2:5]
print(parcalanmis)

print(liste2[-1])
print(liste2[::2])

liste3 = [3,5,"mert",True,1.3,3,5,"mert"]
liste3.pop()
print(liste3)

liste3.append("semih")
print(liste3)

liste3.remove(3)
print(liste3)

liste3.pop(3)
print(liste3)

sayi = liste3.count(5)
print(sayi)

liste4 = [1,2,3]
liste5 = [3,4,5]
liste4.extend(liste5)
print(liste4)
print(liste5)

liste6 = liste4 + liste5
print(liste6)

liste7 = [4,56,78,15,2,11]
liste7.sort()
print(liste7)

print("----------")
liste7 = [4,56,78,15,2,11]
yeni_liste = sorted(liste7)
print(liste7)
print(yeni_liste)

ornek = "Pausiber python 101"
dizi = ornek.split("p")
print(dizi)

cumle = "PauSiber Python"
cumle = list(cumle)
print(cumle)

my_set = {1,2,3,4,4,5,5}
#print(my_set)

my_set1 = {1,2,3,3,3,4,5}
my_set2 = {4,4,4,5,5,6}
#print(type(my_set1))
print(my_set1.union(my_set2))
print(my_set1.intersection(my_set2))

my_tuple = (1,2,3)
print(type(my_tuple))
print(my_tuple)
my_tuple[1] = 7
print(my_tuple)

tek_eleman_tuple = (1,)
print(type(tek_eleman_tuple))

my_dict = {
    "isim": "ahmet",
    "soyisim": "kaya"
}

print(my_dict["isim"])

my_dict = {
    "ad": "mehmet", # items 
    "soyad": "kaya",
    "memleket": "istanbul",
    "yas": 18
}

print(my_dict.get("yas"))

sayi1 = 100 
sayi2 = 50 
sayi3 = 170

if sayi1 > sayi2:
    toplam = sayi1 + sayi2
    print("sayi1 sayi2'den büyüktür")
    if sayi3 > sayi1:
        toplam += sayi3 
        print("sayi3 sayi1den büyüktür")
        print(toplam)
    
elif sayi1 == sayi2:
    print("sayi1 sayi2'ye eşittir") 
else: 
    print("sayi1 sayi2'den küçüktür")



