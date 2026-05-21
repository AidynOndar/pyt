#1
tst = {1, 3, 6, 7, -9, 12}
for el in tst:
    print(el)
    if el == -9:
        break
#2 
tst = [7, 1, 2, 5, 0, 3, 9]
summa = 0
for num in tst:
    if num == 0:
        break
    summa += num
print(summa)
#3
tst = 897654
num_str = str(tst)
result_list = []
for char in num_str:
    result_list.append(int(char))  
    if int(char) == 6:
        break 
print(result_list)