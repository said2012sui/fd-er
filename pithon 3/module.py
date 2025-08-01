# Введение в модули Python: random

# Библиотека random предоставляет функции для генерации случайных чисел.

# 1 практика Случайное число в диапазоне

# import random

# print(random.randint(1,100))

# 2 практика Cлучайное число с плавающей точкой

# import random

# print(random.uniform(1,100))

# # 3 случайный выбор из списка изпользуя функции choise
# import random
# list = ["Said", "Ulanbek","Alibek", "ALihan"]
# print(random.choice(list))



# 2 библиотека time]
# import time
# time.sleep(3)
# print("hello")

# import time
# while True:
#     print(time.ctime())
#     time.sleep(1)
#     break
    
# import pyfiglet

# text = "Alihan"
# print(pyfiglet.figlet_format(font="slant", text=text))
# print(pyfiglet.figlet_format(font="graffiti", text=text))

# import random

# go = random.randint(1, 10)
# goo = int(input("Угадай число от 1 до 10: "))

# if goo == go:
#     print("Ты угадал!")
# else:
#     print(f"Не правиьлно")

# import pyfiglet

# text = "Alihan"
# print(pyfiglet.figlet_format(font="slant", text=text))
# print(pyfiglet.figlet_format(font="standart", text=text))
# print(pyfiglet.figlet_format(font="big", textextt=text))
# print(.pyfigletfiglet_format(font="block", text=text))
# print(pyfiglet.figlet_format(font="bubble", =text))


# 2 библиотека time]
# import calendar
# print(calendar.calendar(2025))

# import random 
# import time

# number = random.randint(1, 20)
# go = time.time()
# ptu = 0

# while True:
#      al = int(input("Угадай число 1,20: "))
#      ptu += 1
#      if al < number:
#          print("Больше")
#      elif al > number:
#        print("Меньше")
# else:
#     print(f"Угадал за {0} попыток!")
# print(f"Время: {round(time.time() - go, 2)} сек.")



# import pyfiglet
# name = input("Как тебя зовут? ")
# print(f"меня зовут,{name}")
# print(pyfiglet.figlet_format(font="slant",text=name))

# import pyfiglet
# import random
# name = input("Как я зовут? ")
# print(pyfiglet.figlet_format(name))
# print(name)

# compliment = ["Ты крут"]
# print(random.choice(compliment))