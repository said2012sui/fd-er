# Работа с файлами в Python

# Работа с файлами в Python включает открытие, чтение, запись и закрытие файлов.

# Основные режимы работы с файлами:

#   'r': Чтение файла (по умолчанию).
#   'w': Запись в файл (создаёт новый файл или очищает существующий).
#   'a': Добавление в файл.

# 1 практика запись в файл 

# with open("bootcamp - 3.txt","w") as file:
#     file.write("hello в python")

    # 2 практика четние ФАЙЛА

# with open ("bootcamp - 3.txt","r") as file:
#         print(file.read())

#  3 практика добавленные файла

# with open ("bootcamp - 3.txt","a") as file:
#     file.write("alibek")
# with open ("index.html","a") as file:
#     file.write("im am legends")

# name = input("Введите своё имя: ")
# with open("users.txt", "a", encoding="utf-8") as file:
#     file.write(name + "\n")

# with open("users.txt", "r", encoding="utf-8") as file:
#     users = file.readlines()
#     print("Список пользователей:")
#     for user in users:
#         print(user.strip())