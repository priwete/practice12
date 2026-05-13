ru_en = {}

file = open('en-ru.txt', 'r', encoding='utf-8')
lines = file.readlines()
file.close()

for line in lines:
    line = line.strip()
    if line == '':
        continue
    
    if ' - ' in line:
        eng, ru = line.split(' - ', 1)
    elif ' – ' in line:
        eng, ru = line.split(' – ', 1)
    else:
        continue
    
    ru_words = ru.split(', ')
    
    for ru_word in ru_words:
        if ru_word in ru_en:
            if eng not in ru_en[ru_word]:
                ru_en[ru_word].append(eng)
        else:
            ru_en[ru_word] = [eng]

ru_words_list = list(ru_en.keys())
ru_words_list.sort()

file = open('ru-en.txt', 'w', encoding='utf-8')
for ru_word in ru_words_list:
    eng_words = ru_en[ru_word]
    eng_words.sort()
    eng_line = ', '.join(eng_words)
    file.write(ru_word + ' – ' + eng_line + '\n')
file.close()

print('ура! файл ru-en.txt создан!')