import string

lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

text = " ".join(lines).lower()
# Удаляем знаки препинания
clean_text = text.translate(str.maketrans('', '', string.punctuation + '«»—…'))

stats = {}
for word in clean_text.split():
    stats[word] = stats.get(word, 0) + 1

print(f"Статистика слов: {stats}")