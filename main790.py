stats = {}
with open("input.txt", 'wt', encoding='UTF-8') as file:
    while True:
        x = input('впишіть кількість голосів')
        if x != 'end':
            file.write(x + '\n')
        else:
            break
votes = open("input.txt", 'r', encoding='UTF-8')
for i in votes:
    parts = i.split()
    name = parts[0]
    count = parts[1]
    if name in stats:
        stats[name] += int(count)
    else:
        stats[name] = int(count)
for name in stats:
    print(name, stats[name])
votes = votes.close()