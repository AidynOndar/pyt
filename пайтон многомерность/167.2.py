lst = [
	[
		[1, 2],
		[3, 4],
	],
	[
		[5, 6],
		[7, 8],
	],
]
lst1 = [item for list in lst for sub in list for item in sub]
res = sum(lst1)
print(res)