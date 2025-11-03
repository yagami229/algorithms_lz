import random
spisok =[]
sort = []
steps = 0
while len(spisok)<100:
    a = random.randint(0,1000)
    if a not in spisok : 
        spisok.append(a)
sort = sorted(spisok)
print(sort)
el = int(input('Введите искомый элемент: '))
found = False
for i in range(len(sort)):
    if sort[i] == el:
        print('Индекс искомого элемента:', i)
        found = True
        break
if not found:
    print('Введенный элемент не найден')
print('Использовался алгоритм линейного поиска')


sort1 = sort.copy()
print(sort1)
elem = int(input('Введите искомый элемент: '))
first = 0
last = len(sort1) - 1 
index = -1
while (first <= last) and (index == -1):
    mid = (first + last)//2
    if sort1[mid] == elem:
        index = mid
    else:
        if elem < sort1[mid]:
            last = mid - 1
        else:
            first = mid + 1
if index != -1:
    print('Индекс искомого элемента:', index)
else: 
    print('Введенный элемент не найден')
print('Использовался алгоритм бинарного поиска')



