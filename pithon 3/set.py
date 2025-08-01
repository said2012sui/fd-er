#множество set изменяемые данные
#{}

# set = {"Ulan","Suimonkul","Said"}
# print(set)

# # методы множества

# set = {"Ulan","Suimonkul","Said"}
# set.add("Umut") #добавляет
# set.remove("Said") # удаляет
# # set.clear() # очищает
# set.pop() # очищает последнее
# print(set)


text = "Сидел барсук в своей норе и ел картошечку пюре"


length = len(text)
print("Длина строки:", length)


new_text = text + '.'
print("Строка после сложения с '.':", new_text)


contains_re = 'ре' in text
print("Содержит 'ре'?", contains_re)


count_re = text.count('ре')
print("Количество 'ре':", count_re)

first_char = text[0]
print("Первый символ строки:", first_char)


odd_index_chars = text[1::2]
print("Символы с нечётными индексами:", odd_index_chars)


word_count = len(text.split())
print("Количество слов в строке:", word_count)


reversed_text = text[::-1]
print("Перевёрнутая строка:", reversed_text)

upper_text = text.upper()
print("Строка в верхнем регистре:", upper_text)