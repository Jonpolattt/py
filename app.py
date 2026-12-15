# Har bir qatordi summasi
A = [[1, 2, 3], [4, 5, 6]]

for i in range(len(A)):
    sum = 0
    for j in range(len(A[i])):
        sum += A[i][j]
    print(f"Qator {i + 1} yig'indisi: {sum}")
# Hamma qatordi summasi bitada
A = [[1, 2, 3], [4, 5, 6]]
sum = 0
for i in range(len(A)):
    for j in range(len(A[i])):
        sum += A[i][j]
print(sum)

# 3.min va max elementlardi topish
A = [[1, 2, 3], [4, 5, 6]]
max = A[0][0]
min = A[0][0]   
for i in range(len(A)):
    for j in range(len(A[i])):
        if A[i][j] > max:
            max = A[i][j] 

        if A[i][j] < min:
            min = A[i][j]
print(max)
print(min)

# Kara Jadvali
n = int(input("n = "))
m = int(input("m = "))

for i in range(n, m): 
    for j in range(n, m):
        print(f"{j}  x {i} = {i * j}")
    print(" ")
    
# Matrisani songa kopaytirish
A = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]
k = int(input('k= '))
n = len(A)
m = len(A[0])

C = [[0]*m for i in range(n)]
for i in range(n):
    for j in range(m):
        C[i][j] = A[i][j] * k
print(C)

# Matrisalardi bir biriga qoshish:
A = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

B = [
    [13, 14, 15, 16],
    [17, 18, 19, 20],
    [21, 22, 23, 24],
]

n = len(A)
m = len(A[0])

C = [[0]*m for i in range(n)]
for i in range(n):
    for j in range(m):
        C[i][j] = A[i][j] + B[i][j]
print(C)



K = "Mirjalol 5 baho oldi. Mirjalol keldi. Mirjalol ketdi"
k1 = K.replace("Mirjalol", "Samandar").replace('5', '10z`')


# harflar bilan ishlas 
ism = 'abdulloh IDU ga keldi'
print(ism.capitalize()) # matindi bosh harifini kata qilib beradi
print(ism.upper()) # barcah matindi kata qilib beradi AAAAA
print(ism.lower()) # barcha matindi kichik qilib beradi aaaa
print (ism.title()) # proble dan keyn birinchi barcha harifni katta qiladi
print(ism.swapcase()) # title chapasi

ism = input('Ism kiriting')
print("["+ism+"]")
print("["+ism.strip()+"]") # hama joydan bosh joylardi olip tashlaydi
print("["+ism.lstrip()+"]") # chapdan bosh joydi olip tashlaydi
print("["+ism.rstrip()+"]") # ong  bosh joydi olip tashlaydi

sozlar = ['Python', 'oson']
print(sozlar)
print(" ".join(sozlar))     # bir olchovlik massivdan odiy matn qilib beradi Python oson
print("-".join(sozlar))     # Python-oson
print("".join(sozlar))     # Pythonoson


# ORTIQCHA PROBLE NI OLIB TASHLASH
matn = "    Salom   dunyo   "
print(matn.split())
print("".join(matn.split()))

print('olma' == 'olma') # true
print('anor' < 'olma') # true
print('olma' < 'olmos') # true
print('ol' < 'olma') # true
print('Olma' < "anor") # true
ismlar = ['vali', "Ali", "bekzod", 'Olim']
print(sorted(ismlar))       # [Ali, Olim, bekzod, vali]
print(sorted(ismlar, key=str.lower))    # ['Ali', 'bekzod', 'Olim', 'vali']  kata kichik ligiga qarameydi
print(sorted(ismlar, key=len))      # matindi uzunligiga qarab sortlab beradi
print(sorted(ismlar, reverse=True))     # Odiy sortlashlardi teskarisini beradi ['vali', 'bekzod', 'Olim', 'Ali']

print(sorted('samarqand')) # odiy matindi sortlab beradi va array korinishiga olib keladi


sonlar = [15, 3, 42, 8, 1.5]
sonlar.reverse() # teskarisi
print(sonlar)
sonlar.sort() # sortlab beradi
print(sonlar)
# Natija: [1.5, 3, 8, 15, 42]

# # 1
# matn = "ABCDEFG"
# print(matn[::-1])

# # 2 
# matn = input('Matn kiriting: ')
# sozlar = matn.split()
# teskarisi = []

# for i in range(len(sozlar)):
#     teskarisi.append(sozlar[i][::-1])
    
# print(" ".join(teskarisi))

# 3 
# matn = input("Matn kiriting: ")
# sozlar = matn.split()
# yangi_sozlar = []

# for soz in sozlar:
#     if len(soz) > 1:
#         yangi_soz = soz[-1] + soz[1:-1] + soz[0]
#     else:
#         yangi_soz = soz
#     yangi_sozlar.append(yangi_soz)

# yangi_matn = " ".join(yangi_sozlar)
# print(yangi_matn)



# 4 
matn = input("Matn kiriting: ")
sozlar = matn.split()
yangi_sozlar = []
unli_harfilar = [ "a", "e", "i", "o", "u", "o"]

# for i in range(len(sozlar))


## ################# 1 vazifa
class Hamyon:
    def __init__(self, boshlangich_balans=100):
        self.balans = boshlangich_balans
        self.tarix = []

    def toldirish(self, summa):
        if summa > 0:
            self.balans += summa
            self.tarix.append(f"+{summa} so'm (Hisob to'ldirildi)")
            print(f"Summa muvaffaqiyatli to'ldirildi. Hisobingizda: {self.balans} so'm")
        else:
            print("0 dan baland summa kiriting!")

    def tolash(self, summa):
        if summa <= 0:
            print("0 dan baland summa kiriting!")
        elif summa > self.balans:
            print(f"Hisobingizda mablag' yetarli emas! Hozirgi balans: {self.balans} so'm")
        else:
            sabab = input("Nima uchun to'lov qilyapsiz: ")
            self.balans -= summa
            self.tarix.append(f"-{summa} so'm (Sabab: {sabab})")
            print(f"To'lov amalga oshirildi. Hisobingizda: {self.balans} so'm")

    def tarixni_korish(self):
        print("\n--- O'tkazmalar tarixi ---")
        for amal in self.tarix:
            print(amal)


hamyonim = Hamyon() 

kirim = int(input("Qancha summa to'ldirasiz: "))
hamyonim.toldirish(kirim)

chiqim = int(input("\nQancha summa to'laysiz: "))
hamyonim.tolash(chiqim)

hamyonim.tarixni_korish()
# ## ################# 7 vazifa
class Talaba: 
    def __init__(this, boshlangich_baho = 0, ):
        this.boshlangich_baho = boshlangich_baho
    
    def qosh (this, baho):
        if baho >= 2 & baho <= 5:
            this.boshlangich_baho = baho
            print(f"bahoyingiz: {this.boshlangich_baho}")
            
            if baho == 2:
                print('Bu bola girt dangasa ish yoqmas takasaltang ekan')
        else:
            print("Kiritilgan baho 2 dan past yoki 5 dan baland")
        

khondamir = Talaba()

bahosi = int(input("Necha bal oldi: "))
khondamir.qosh(bahosi)

# # Mahsulot classi
# class Mahsuot:
#     def __init__(self, name, value):
#         self.name = name
#         self.value = value

#     def chegirma(self, foiz = 10):
#         print(f"{self.name}ning chegirmadagi narxi ${(1-foiz/100)*self.value} bo'ldi")
    
# m1 = Mahsuot("Iphone 18 pro max",1800)
# m1.chegirma(15)
# # 10


class Kutubxona:
    def __init__(self):
        self.kutubxona = []
    
    def kitob_qush(self,nomi):
        if nomi in self.kutubxona:
            print("Bu kitob mavzjud")
        else:
            self.kutubxona.append(nomi)

    def kitob_bormi(self,nomi):
        if nomi in self.kutubxona:
            return True
        return False
    
k1 = Kutubxona()
k1.kitob_qush("O'tkan kunlar")
k1.kitob_qush("Eh kiber 3-25")
print(k1.kutubxona)
print(k1.kitob_bormi("O'tkan kunlar"))
