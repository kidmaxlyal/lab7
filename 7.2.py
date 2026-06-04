a = [1, 3, 4, 5, 6, 7, 3, 6, 8, 8]
seen = set()
duplicates = set()
for i in a:
    if i in seen:
        duplicates.add(i)
    else:
        seen.add(i)
if duplicates:
    print('Повторяющиеся элементы:', list(duplicates))
else:
    print('Повторяющихся элементов нет!')