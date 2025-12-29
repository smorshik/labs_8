text = input('впишіть свій текст: ')
with open('input.txt', 'w') as file:
    force = file.write(text)
    words = text.split()
stats = {}
for i in words:
    if i in stats:
        stats[i] += 1
    else:
        stats[i] = 1
sort_list = []
for words in stats:
    count = stats[words]
    sort_list.append((count, words))
sort_list.sort(key=lambda x: x[1])
sort_list.sort(key=lambda x: x[0], reverse=True)
for i in sort_list:
    print(i[1])

