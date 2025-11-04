multiTable = []
for i in range(1, 13):
    row = []
    for j in range(1, 13):
        row.append(i * j)
        multiTable.append(row)
    for row in multiTable:
        print(row)
