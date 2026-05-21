#1
lst = ['1', '2', '3', '4', '5']
for el in lst:
 print(el)

#2
lst1 = (1, 2, 3, 4, 5)
for el1 in lst1:
 print(el1)

#3
lst2 = {'a', 'b', 'c', 'd', 'e'}
for el2 in lst2:
 print(el2)

#4
lst3 = 'abcde'
for el3 in lst3:
 print(el3)  
#5
lst4 = 12345
for el4 in str(lst4):
 print(el4)

#6
lst5 = [1, 2, 3, 4, 5]
for el5 in range(len(lst5)):
 lst5[el5] +=2
 print(lst5)
 