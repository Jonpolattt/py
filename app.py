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

