# # Класс и обьект 

# # Класс — это шаблон (структура) для создания объектов.
# # Объекты — это конкретные экземпляры класса, которые имеют свойства (атрибуты) и действия (методы).


#   # 1.  Объединение данных и логики: Свойства и методы объединяются в одном блоке.
#   # 2.  Переиспользование кода: Можно создавать много объектов одного класса.
#   # 3.  Упрощение работы: Код становится структурированным и понятным.
#   # 4.  ООП: Классы — основа объектно-ориентированного программирования (ООП).

# 1 практика

class Car:# название класса 
    def __init__(self,name, model,year,price):# init конструктор
        self.name = name # экземпляр
        self.model = model # экземпляр
        self.year = year # экземпляр
        self.price = price # экземпляр

    def info(self): #  info метод
        print(f"названиие машины{self.name} модель {self.model} год выпуска {self.year} цена {self.price}")
 
object = Car( " BMW","M5 F90 competition",2025,1500000) # вызываем класса
object.info() # вызываем метод

# class work
class Tank:
    def __init__(self,name,model,year,price):
        self.name = name
        self.model = model
        self.year = year
        self.price = price
    
    def info(self):
        print(f"название машины{self.name} модель {self.model} год выпуска {self.year} цена {self.price}")

object = Tank("T90","MS",1992,5000000)
object.info()