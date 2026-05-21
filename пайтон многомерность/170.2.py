lst = [
	{
		'a': 1,
		'b': 2,
		'c': 3
	},
	{
		'a': 4,
		'b': 5,
		'c': 6
	},
	{
		'a': 7,
		'b': 8,
		'c': 9,
	},
]
# Проходим по каждому словарю в списке
for dct in lst:
    # Выводим пары ключ-значение
    for key, value in dct.items():
        print(key, value)