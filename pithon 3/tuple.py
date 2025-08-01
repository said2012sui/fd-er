# кортеж tuple не изменяемые данные

# tuple = (12,13,14)
# print(type(tuple))

#методы кортежа
tuple = ("Said","Alibek","Elnur",)
# a = tuple.count("Alibek") # санап берет
# a = tuple.index("Said")  # катарын санап берет


print(len(tuple))

one_item = (5,)

tuple_data = (1, 2, 3, 'a', 'b', 'c')
print(len(tuple_data))  

tuple_data = ('float', 'str', 'int')
print('str' in tuple_data)  

t = (23, 45, 67, 89, 90, 12, 23, 45)
print(t[2])  
print(t[5])  

tuple_data = (1, 2, 3)
list_data = list(tuple_data)
print(list_data) 
