text = input('впишіть текст: ').split( )
with open("output.txt", "wt", encoding="UTF-8") as file_output:
    for word in text:
        file_output.write(word + "\n")
file_output = open("output.txt", "r", encoding="UTF-8")
lines = file_output.read()
file_output.close()
print(lines)