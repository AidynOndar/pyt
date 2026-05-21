lst = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f'],
    ['g', 'h', 'i']
]

res = ''

for list in lst:
    for char in list:
        res += char 

print(res)