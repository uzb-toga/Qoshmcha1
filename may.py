# birinchi

a = [] 
print(a)

#ikkinchi

a=[1,2,3,4,5,]
print(a)

#uchinchi

meva=[f'banan,orik,olma,shaftoli']
print('brinch neva', meva[0])

print ('ohirg meva', meva[-1])

#tortinchi

a=[f'Banan,olma, nok,']

a.append['anor']

print('yang royhat'.a)

#beshinchi

a=[1,2,3,4,5]
a[1]=20
print('yanglangan royhat:', a)

#oltinchi

a=[f'olma,banan,nok,gilos']
a.remove('banan')
print(' yangi royhat',a)

#yettinchi

a=[f'olma,banan,gilos,qulpnay']
a=len(a)
print( 'royxat uzinligi :', a)

#sakkizinchi

a=[f'olma,banan,gilos,qulpnay']
a=reversed(a)
print( ' text royhati :', a)

#toqqiz

sonlar = [5, 2, 9, 1, 7]

sonlar.sort() 

print(" osish tartib:", sonlar)

#10 
list = [1, 2, 5, 3, 4, 5]
list.count(5)
print(list)
#11

# ORTA DARAJA

#on bir
list = []
for qol in range(1,6,1):
    son = input("sonni kiriting: ")
    list.append(son)
print(list)

#onikki
a=[1,2,3,4,5,6,6,7,7,6,6,6,5,4,3,2,2,3,4,5,6,7,6,5,4,3,]
print(max(a))
print(min(a))

#on uch
list = [1, 2, 5, 3, 4, 5]
son = sum(list)       
print(son)



#on tort
list = [1, 2, 5, 3, 4, 5]
list.copy()
print(list)



#on besh
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list1.extend(list2)
print(list1)


#on olti
list = [1, 2, 5, 3, 4, 5]
print(list[0:3])

#on yetti
sonlar = [1, 3, 5, 7, 9]
s = 5
if s in sonlar:
    print("Son ro'yxatda mavjud.")
else:
    print("Son ro'yxatda mavjud emas.")

#on sakkiz


#on toqqz
s = ['olma', 'banan', 'shaftoli', 'uzum']

for indexx, a in enumerate(s):
    print(indexx, a)