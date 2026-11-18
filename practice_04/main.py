print("Задание 1")
x = 12

def show():
    x = 2
    print(x)

show()
print(x)

#Внутри функции show() используется локальная переменная x = 2. 
#Она создается в момент вызова функции и удаляется после её завершения.
#Снаружи используется глобальная (внешняя) переменная x = 12. 
#Функция не изменила внешнюю переменную, она создала свою собственную внутри себя.

print("Задание 2")
def total(*args):
    return sum(args)

print(total(2, 3, 4))

print("Задание 3")
def person(**kwargs):
    name = kwargs.get("name", "Гость")
    age = kwargs.get("age", 0)
    return name, age

print(person(name="Иван", age=18))

print("Задание 4")
def increase(x):
    return x + 2

def apply(func, value):
    return func(value)

print(apply(increase, 3))

print("Задание 5")
def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n - 1)

countdown(3)
