n = 1
file_text = open("input.txt", "wt", encoding="UTF-8")
for i in range(9):
    file_text.write(str(n + i) + "\n")
file_text.close()
def calculate_sum():
    data = open("input.txt", "rt", encoding="UTF-8")
    total = 0
    for line in data:
        total += int(line)
    data.close()
    return total
print(calculate_sum())