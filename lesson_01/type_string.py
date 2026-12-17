age = 18 #intenger
price = 18.8 #float
name = "DADA" #string
is_name = True #boolean

fruits = ["apple", "banana", "cherry"]
ages = [23, 18, 76]
person = {
    "name": "DADA",
    "age": 18,
}
coordinates = (78.78, 356,67)
unique_numbers = {1, 2, 3, 3, 4, 5, 6, 7, 8, 9}

print(type(age))
print(type(coordinates))
print(type(name))
print(type(unique_numbers))
print(type(person))
print(unique_numbers)
#==================================================

s1 = "Victor"
s2 = ' I want to say \"hello\"'
print(s1 + s2)
s3 = "First str\nSecond str \nThird str"
print(s3)

first_name = "Sveta"
last_name = "Svetlaya"
full_name = first_name + " " + last_name
print(full_name)

long_str = " Mama "*10
print(long_str)

city = "New York"
temperature = 27
text = f"The temperature is {temperature} in {city}"
print(text)

word = "Privet"
print(word[0]) # Символ с индексом 0
print(word[3])  #  Символ с индексом 3
print(word[3:5])  #  Символы с индекса 3 до 4
print(word[3:])  #   От индекса 3 до конца
print(word[:5])  #   От начала до индекса 4
print(word[1:len(word)])   #  От индекса 1 до конца (len(word) = 6)
print(word[-1])  # Последний символ
print(word[::-1])  #  Вся строка с шагом -1, то есть задом наперёд

text1 = " I like walking "
text2 = "i love walking "
print(text1)
print(text2)

print(text1.lower())  # Все буквы в нижний регистр
print(text2.upper())  #  Все буквы в верхний регистр
print(text1.title())  #  Каждое слово с заглавной буквы
print(text2.title())
print(text2.capitalize())  #  Только первая буква строки заглавная, остальные строчные

print(text1.strip()) #  Убирает пробелы с обоих концов
print(text1.lstrip())  #  	Убирает пробелы только слева
print(text1.rstrip())  #  Убирает пробелы только справа

print(text1.strip().replace('walking', 'hiking'))  #  Сначала убирает пробелы, затем заменяет слово

parts = text2.split(' ')  #  Делит строку по пробелу в список. Из-за пробела в конце появляется пустая строка
print(parts)
print(" ,".join(parts))  # Склеивает элементы списка, вставляя между ними ,
print(text2.find('walking'))  # Индекс начала подстроки (-1, если не найдена)
print("abracadabra".count('a'))  # Сколько раз встречается a
print("abracadabra".index('a'))  # Индекс первого вхождения a (если нет, будет ошибка ValueError)
print("232323".isdigit())  #  Все символы цифры?
print("232323b".isdigit())  #  Там есть буква b
print("Hhnjgjggfg".isalpha())  #  Все символы буквы?

# 16.12.2026 ---> "Year: 2026, month: 12, day: 16"

data = "16.12.2026"
day, month, year = data.split(".")
print(f"Year: {year}, month: {month}, day: {day}")

data1 = "16.12.2026"
data1 = data1.split(".")
print(f"Year: {data1[2]}, month: {data1[1]}, day: {data1[0]}")

data2 = "My name is {} and I'm {} years old.".format("Sveta", 13)
print(data2)

