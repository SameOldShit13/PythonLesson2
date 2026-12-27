#print("Доброе утро")
#x = 5
#y = 6
#sum = x + y
#print ("Сумма =",sum)
#y = int(input ("Введите число "))
#print(y)
#sum = x + y
#print ("Сумма =",sum)
#v = y**3
#print (f"Объем куба равен {v}")
name = input ("Введите Имя ")
lname = input ("Введите Фамилию ")
sname = input ("Введите Отчество ")
y = int(input ("Введите Возраст "))
p = input ("Введите Город ")
print (f"ФИО: {name} {lname} {sname};",f"\nВозраст: {y};",f"\nГород: {p}.")

a = int(input ("Введите число a "))
b = int(input ("Введите число б "))
sum = a+b
dif = a-b
mul = a*b
div = a/b
print (f"Сумма = {sum};", f"\nРазность = {dif};", f"\nПроизведение = {mul};", f"\nЧастное = {div}.")

side = int(input ("Введите длину стороны квадрата: "))
S = side ** 2
P = side * 4
V = side **3
print (f"Площадь квадрата:  {S};",f"\nПериметр квадрата: {P};",f"\nОбъем куба: {V}.")

t = input ("Введите Название товара: ")
s = int(input ("Введите цену товара: "))
x = int(input ("Введите кол-во товара: "))
z = int(input ("Введите Сумму: "))
print (f"========== ЧЕК ==========\n Товар: {t}", f"\nR\Кол-во = {x};", f"\nЦена = {s};", f"\nПолучено = {z}.")