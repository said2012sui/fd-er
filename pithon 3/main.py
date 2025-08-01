# print("hello world bootcamp 3")
# print(2025)
 
#  print - бул терминалга чыгарат  

 # name = input("логин жазыныз:")
# print(name)

#int = 12 # жонокой сандар
#float = 2.1 # болчок сандар

 
#str = "строка ковычками" 'одинарный' """диалог """
#bool = true  == 1 False == 0


# f - строка форматирования

#name = "Адыл"
#age  = 22
#year = 2003
#print(f"Адамдын аты {name} возраст {age} Год рождения {year}")


# класная работа

# name = "Саид"
# age = 10
# year = 2014
# adres = "Бишкек "
# hobby = "футбол"
# lovemachine = "bmw"
# print(f"менин атым {name} мне лет {age} такого я года {year} мой адрес {adres} мое хобби {hobby} любимая машина {lovemachine}



import pyttsx3
engine = pyttsx3.init()

rate = engine.getProperty('rate')
engine.setProperty('rate', rate - 50)  
engine.setProperty('volume', 50)  
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.say("жава скрипт очень сложный")
engine.runAndWait()
 