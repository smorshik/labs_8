import textwrap
n = int(input("кількість букв у рядку: "))
text = "Python is a widely used high-level, general-purpose, interpreted," \
" dynamic programming language. Its design philosophy emphasizes code readability," \
" and its syntax allows programmers to express concepts in"
" fewer lines of code than would be possible in languages such as C++ or Java."
formatted_text = textwrap.fill(text, width=n)
print(formatted_text)