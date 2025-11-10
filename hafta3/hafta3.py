# isimler = ["Ahmet" , "Mehmet", "Ali"]

# print(isimler[0])
# print(isimler[1])
# print(isimler[2])

# for name in isimler :
#     print(name)

# isim = "python"
# for harfler in isim:
#     print(harfler)

#RANGE()

# for num in range(0,10,3):
#     print(num)


# liste1 = [1,2,3]
# liste2 = ["a","b","c"]

# for eleman in liste1:
#     for harf in liste2:
#         print(eleman,harf)

# liste = [[1,2,3],[4,5,6],[7,8,9]]

# for satir in liste :
#     for index in satir:
#         print(index)


# liste = [ 1,2,3,4,5]
# for sıra in liste:
#     if sıra == 3:
#         break
#     print(sıra) 

# liste = [ 1,2,3,4,5]
# for sira in liste :
#     if sira== 3 :
#         continue
#     print(sira)


# i = 0
# while i <10:
#     print(i)
#     i+=1

# while True :
#     print("python")


# my_list = [1,2,4,5]
# for x in my_list :
#     if x ==3 :
#         print("Öge bulundu.")
#         break
#     print(x)
# else:
#     print("Öge bulunamadı.")


# for sayi in range(1,101):
#     if sayi > 1:
#         if sayi == 2:
#             print("2 asal sayidir.")
#             continue
#         for i in range(2,sayi):
#             if(sayi %i) ==0:
#                 break
#         else :
#             print(f"{sayi} bir asal sayidir")

# def bir_fonksiyon():
#     print("Merhaba")

# bir_fonksiyon()

# def toplama(sayi1,sayi2):
#     return sayi1+sayi2

# print(toplama(5,7))

# def fonksiyon(isim,yas):
#     print(f"{isim}, {yas}")

# fonksiyon("Ahmet","25")

# fonksiyon(yas = 15 , isim = "Ayşe")


# def bos_fonksiyon ():
#     pass


def bircok_parametre(*args, **kwargs):
    print(args)
    print(kwargs)

bircok_parametre(1,2,"is",3,isim="Ali", meslek = "Yazılımcı")


