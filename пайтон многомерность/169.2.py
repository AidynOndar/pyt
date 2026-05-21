lst = [
    [
        [1, 3],
        [5, 7],
    ],
    [
        [2, 4],
        [6, 8],
    ]
]

cum = 0

for matrix in lst:
    for row in matrix:
        for element in row:
            cum += element

print(cum)