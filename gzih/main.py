# print("Név: John\n Kor:23")
# print("Név: John\t Kor:23")

# print("alma", "banán", "cseresznye", sep=",")
# print("Első sor", end=" : ")

# for i in range(5):
#     szam = int(input("Adj meg egy számot Avuculus!: "))
#     if szam % 2 != 0:
#         print (szam)

# osszeg=0
# hany_termek=int(input("Hány Avunculust vásároltál?: "))
# for i in range(hany_termek):
#     ar = int(input("Add meg Avunculus árát:"))

# atlag=osszeg/hany_termek

# if atlag >= 5000:
#     print("Drága Avuncular")
# elif atlag >= 2000:
#     print("Közepesen drága Avuncular")
# elif atlag < 2000:
#     print("Ócsó Avuncular")
# else:
#     print("Az Avunculusod hibás")

# helyes_kod=False
# while not helyes_kod:
#     kod=input("Add meg a széf kódját:")
#     if kod == "246":
#          print("Kinyílt Avunculus szája!")
#          helyes_kod=True
#     else:
#          print("Avunculus ma nem nyitja ki a száját!")
#          probalkozas+=1
# print(f"Próbálkozásaid száma: {probalkozas}")
# probalkozas=0
# for i in range(5):
#     kod=input("Add meg a széf kódját:")
#     if kod == "246":
#         print("Kinyílt a széf!")
#         break
#     else:
#         print("Széf zárva maradt!")
#         probalkozas+=1

# print(f"A próbálkozások száma: {probalkozas}")

# probalkozas=0
# for i in range(3):
#     pinkod=input("Add meg a széf kódját:")
#     if pinkod == "123":
#         print("Helyes a pinkód")
#         break

# i = 0
# while i <= 3:
#     pinkod=input("Add meg a széf kódját:")
#     if pinkod == "123":
#         print("Helyes a pinkód")
#         break
#     else:
#         i+=1
#         if i== 3:
#          print("Túl sok próbálkozás, kizárunk téged!")
#         break

# szamok = []
# szam = int(input("Adj meg egy számot (0 a kilépéshez): "))

# while szam != 0:
#     szamok.append(szam)
#     szam = int(input("Adj meg egy számot (0 a kilépéshez): "))

# print("A bevitt számok összege:", sum(szamok))

# if szamok:
#     print("A bevitt számok átlaga:", sum(szamok) / len(szamok))

# szamok = []

# for i in range(5):
#     bekertszam = int(input("Adj meg egy számot: "))
#     szamok.append(bekertszam)

# for szam in szamok:
#     print(szam)

# nevek = []
# for i in range(5):
#     nev = input("Adj meg egy nevet: ")
#     nevek.append(nev)

# for n in nevek:
#     print(n)

# print(nevek[2])
# print(nevek[-1])

# nevek.remove(0)
# for n in nevek:
#     print(n)

lista = ["Viktória", "Sirius", "Elemér", "Károly"]
nev_index = lista.index("Károly")
print(f"A név ezen az indexen található: {nev_index}")

vasarlasok =[]
for v in range(4):
    ar=int(input("Mennyi volt a vásárlás értéke?"))
    vasarlasok.append(ar)

for vasar in vasarlasok:
    if vasar == 5000:
        print("Volt benne drágább értékű vásárlás.")