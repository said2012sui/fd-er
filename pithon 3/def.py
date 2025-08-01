# Функции в Python помогают организовать и повторно использовать код. 
# Они позволяют разбить программу на логические блоки, 
# чтобы сделать ее более читаемой и удобной в поддержке.
# принимает аргумент и возращает значение то есть результат



# 1 практика 
def my_func(): # название функции
    print("hello world")

my_func() # вызов функции

# 2 практика работа с аргументами

# def person(name,age,year,height):
#     return name , age , year , height
    
# print(person("Naruto", 19,2006,180))



## 3 практика args kwargs

# def person(*args):
#     return args
    
# print(person("Naruto", 19,2006,180))

# def person(**kwargs):
#     return kwargs
# print(person(name = "Naruto",age =  19,year = 2006,height = 180))

# виды ошибки

# a=1 /0
# print(a) # zero error

# a = 1
# print(float (a)) # value error




# def sy_hello(*args):
#     for name in args:
#         print(f"Привет, {name} end ",)

# sy_hello("Сайд","Эрбол","Анас")  

def сложить(a, b):
    return a + b

def умножить(a, b):
    return a * b


print("Сумма 3 + 5 =", сложить(3, 5))        
print("Произведение 4 * 6 =", умножить(4, 6))  


def проверить_возраст(возраст):
    if возраст >= 18:
        return "Вход разрешён"
    else:
        return "Вход запрещён"


print(проверить_возраст(20))  
print(проверить_возраст(15))  
print(проверить_возраст(18))  

def найти_чётные(список):
    чётные = [x for x in список if x % 2 == 0]
    return чётные


ввод = [1, 2, 3, 4, 5, 6]
вывод = найти_чётные(ввод)
print("Чётные числа:", вывод)  # [2, 4, 6]