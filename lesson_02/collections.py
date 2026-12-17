#============== Tuple ========= не зменяем
point = (10, 20)
print(point)
print(type(point))
single = (10,)
print(single)
print(type(single))
another_tuple = 1, 2, 3
print(another_tuple)
print(type(another_tuple))
print(another_tuple)
print(type(another_tuple))
print(type(10))

print(point[0])
print(point[-1])
print(len(point))

#point[1]= 2 нельзя, так как tuple неизменяем
x,y = point
print(f"x = {x}, y = {y}")

def min_max(values):
    return min(values), max(values)

low, high = min_max([6, 10, 0, 79])
print(f"low = {low}, high = {high}")

#=================== Dict ===================
person = {
    "name": "Ivan",
    "age": 20,
    "city": "Limassol"
}
empty_dict = {}

print(person)
print(len(person))
print(person["name"])
print(person["age"])
print(person["city"])

person["email"] = "dffdf@kdf.df"
print(person)
# print(person["family"])  KeyError

print(person.get("family"))
print(person.get("family", "Not found"))

person["email"] = "dffdsdf@kdf.df"
print(person)

del person["email"]
print(person)

print("name" in person)
print("email" in person)

dict_any_types = {
    1: "Ivan",
    "two": 2,
    (0,1):"ggdfg",
}

dict_any_types[(True, False)] = True
print(dict_any_types)
dict_any_types[(False, True)] = False
print(dict_any_types)

prices = {
    "milk": 3,
    "bread": 4,
    "eggs": 5
}
for product in prices:
    print("product:",product)

for product, price in prices.items():
    print(f"product: {product}, price: {price}$")

print(list(prices.keys()))
print(list(prices.values()))
print(list(prices.items()))
print(sum(prices.values()))

#==============  SET  ==================== множества
colors = {"red", "green", "blue", "green", "yellow"}
print(colors)
print(type(colors))
empty_set = set()
empty_dict = {}
print(type(empty_set))
print(type(empty_dict))

names = ["Ivan", "Masha", "Ivan", "Dima", "Ivan"]
print(names)
unique_names = set(names)
print(unique_names)

colors.add("black")
print(colors)

colors.discard("black")
print(colors)
colors.discard("black")
print(colors)
print("black" in colors)
print("red" in colors)

a= {1,2,3,4}
b= {3,4,5,6}
print(a & b) # пересечение {3,4}
print(a - b)  # разность {1, 2}
print(b - a)  # разность {5, 6}
print(a | b)  # обьединение {1, 2, 3, 4, 5, 6}

english_leng = {"Anna", "Zanna", "John", "Joey"}
german_leng = {"Zanna", "John", "Denis"}
print("Знают 2 языка:", english_leng & german_leng)
print("Знают хотя бы 1 язык:", english_leng | german_leng)

raw_numbers = [9, 0, 7, 3, 0, 5, 7,2,8]
print(sorted(set(raw_numbers)))

# Создайте список из 5 любимых блюд.
#
# #   а) выведите первое и последнее блюдо;
#
# #   б) добавьте ещё одно блюдо в конец;
#
# #   в) отсортируйте список по алфавиту и выведите его.

lieb_speise = ["Gulash", "Suppe", "Manti", "Plov", "Doner"]
print(lieb_speise[0], lieb_speise[-1])
lieb_speise.append("Borsh")
print(lieb_speise)
lieb_speise.sort()
print(lieb_speise)




