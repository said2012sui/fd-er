# Тема цикл while and for 

# while переводиться как пока безконечный цикл 
# for переводиться как для опредленный цикл 

# операторы 
# range, break,continue 

# += инкремент  добавляется единица которые мы добавим 
# -= дикремент  уменьшает на единицу который мы добавим


# 1 практика с циклом for


# for i in range(1,50):
#     print("прости меня")

    # 2 практика с циклом while

# number = 1
# while number < 100:
#     print(number)
#     number += 1

# 3 практика бесконечный цикл

# while True:
#     print("hello bootcemp - 3")
    




#  4  практика с изпользованием break and contunie цикл for and while

# for i in range(1,100):
#     if i == 50:
#        
    
# for i in range(1,100):
#     if i == 50: break
#     print(i)
#         continue
#     print(i)

# i = 1
# while i <= 100:
#     print(i)
#     if i == 50:
#         break
#     i += 1

    
# for i in range(1,100):
#     if i == 50: break
#     print(i)
#     continue
#     print(i)


summa = 0
while True:
    num = int(input("Введите число (0 для выхода): "))
    if num == 0:
        break
    summa += num

print("Сумма введённых чисел:", summa)


for i in range(1, 21):
    if i % 2 == 0:
        print(i)