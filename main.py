import math

"""1. Рядки (Strings):

-Напишіть функцію, яка приймає рядок і повертає його довжину.
-Створіть функцію, яка приймає два рядки і повертає об'єднаний рядок.
"""
def length_counter(string):
    return len(string)
print("1. Рядки (Strings)")
print(f"Length of the string is: {length_counter("I can count length")}")


def double_string(string1, string2):
    long_string = f"{string1} {string2}"
    return long_string

print(f"United string: {double_string("I love travelling", "I love to read books")}" )


"""
2. Числа (Int/float):

-Реалізуйте функцію, яка приймає число і повертає його квадрат.
-Створіть функцію, яка приймає два числа і повертає їхню суму.
-Створіть функцію яка приймає 2 числа типу int, виконує операцію
 ділення та повертає цілу частину і залишок."""


def number_square(number):
    return math.pow(number, 2)

print("2. Числа (Int/float):")
print(f"number_square: {number_square(5)}")


def summ(number1, number2):
    return number1 + number2

print(f"Summ: {summ(2, 3)}")


def divide_with_remainder(number1, number2):
    return divmod(number1, number2)

print(f"Division with remainer: {divide_with_remainder(10, 3)}")


"""3. Списки (Lists):

-Напишіть функцію для обчислення середнього значення списку чисел.
-Реалізуйте функцію, яка приймає два списки і повертає список, 
який містить спільні елементи обох списків."""

def average_num(some_list):
    if not some_list:
        return 0
    total_some = 0
    for i in some_list:
        total_some += i
    return total_some/len(some_list)

print("3. Списки (Lists)")
print(f"average_num: {average_num([100,23,33,14,52,61,7])}")

def uniq_elements(list1, list2):
    result = []
    [result.append(x) for x in list1 if x in list2 and x not in result]
    return result

print(f"uniq_elements {uniq_elements([1, 5, 3], [3, 5, 6])}")

"""4. Словники (Dictionaries):

-Створіть функцію, яка приймає словник і виводить всі ключі цього словника.
-Реалізуйте функцію, яка приймає два словники і повертає новий словник, 
який є об'єднанням обох словників."""

def keys_filter(our_dict):
    return our_dict.keys()

print("4. Словники")
print(f"Dictionary keys: {keys_filter({"one": 1, "two": 2, "three": 3})}")


def united_dict(dict1, dict2):
    return dict1 | dict2

print(f"United dictionary: {united_dict({1: "one", 2: "two", 3: "three"}, {4: "four", 5: "five", 6: "six"})}")


"""5. Множини (Sets):

-Напишіть функцію, яка приймає дві множини і повертає їхнє об'єднання.
-Створіть функцію, яка перевіряє, чи є одна множина підмножиною іншої."""


def united_set(set1, set2):
    return set1 | set2

print("5. Множини")
print(f"United set: {united_set({1, 2, 3, 4, 5, 6, 7}, {5, 6, 7, 8, 9, 10})}")


def subset_check(set1, set2):
    return set1.issubset(set2)

print(f"Subset check: {subset_check({5, 6, 7}, {5, 6, 7, 8, 9, 10})}")


"""6. Умовні вирази та цикли:

-Реалізуйте функцію, яка приймає число і виводить "Парне", 
якщо число парне, і "Непарне", якщо непарне.
-Створіть функцію, яка приймає список чисел і повертає новий список,
 що містить тільки парні числа."""

print("6. Умовні вирази та цикли")

def even_odd_check(number):
    print ("Парне" if number % 2 == 0 else "Непарне")

print("Even/odd checking: ")
even_odd_check(4)
even_odd_check(7)

def even_numbers(mix_numbers_list):
    even_numbers = []
    for i in mix_numbers_list:
        if i % 2 == 0:
            even_numbers.append(i)
    return even_numbers

print(f"Even numbers: {even_numbers([1, 2, 3, 4, 5, 6, 7])}")

"""
7. Написати лямбда-функцію визначальну парне/непарне."""

check_even_number = lambda x: x % 2 == 0

print("7. Написати лямбда-функцію")
print(check_even_number(7))
print(check_even_number(6))

