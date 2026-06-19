from itertools import product


def calculator(file1, file2):
    operation = 1
    while operation != "0":
        operation = input("Выберите операцию: Объединение, Пересечение, Вычитание, Декартово произведение, Выборка. Чтобы выйти, введите 0. ")
        if operation == "Объединение":
            print(file1 | file2)
        if operation == "Пересечение":
            print(file1 & file2)
        if operation == "Вычитание":
            try:
                print(file1 - file2)
            except:
                print(file2 - file1)
        if operation == "Декартово произведение":
            print(list(product(file1, file2)))
        if operation == "Выборка":
            condition1 = input("Выберите условие для первого множества:  >, <. ")
            arr1 = []
            if condition1 == ">":
                number1 = int(input("Больше какого числа: "))
                for x in file1:
                    if x > number1:
                        arr1.append(x)
                print(arr1)
            if condition1 == "<":
                number1 = int(input("Меньше какого числа: "))
                for x in file1:
                    if x < number1:
                        arr1.append(x)
                print(arr1)
            condition2 = input("Выберите условие для первого множества:  >, <. ")
            arr2 = []
            if condition2 == ">":
                number2 = int(input("Больше какого числа: "))
                for x in file2:
                    if x > number2:
                        arr2.append(x)
                print(arr2)
            if condition2 == "<":
                number2 = int(input("Меньше какого числа: "))
                for x in file2:
                    if x < number2:
                        arr2.append(x)
                print(arr2)


with open(f'{input("Имя первого файла: ")}', 'r') as f:
    a = {int(line.strip()) for line in f}

with open(f'{input("Имя второго файла: ")}', 'r') as f:
    b = {int(line.strip()) for line in f}

calculator(a, b)