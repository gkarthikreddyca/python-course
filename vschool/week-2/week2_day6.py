#Sets and Dictionaries

#Question 1: Set basics (5 marks)
from collections import Counter, defaultdict


numbers = [4, 7, 4, 9, 7, 2, 9, 4]
numbers_set = set(numbers)
print(f"Unique: {sorted(numbers_set)}")
print(f"Count: {len(numbers_set)}")
numbers_set.add(10)
numbers_set.discard(4)
print(f"After changes: {sorted(numbers_set)}")
print(f"7 in set: {7 in numbers_set}")
#predict what type({}) and type(set()) print  #dict and set
print(type({}))
print(type(set()))


#Question 2: Set operations (6 marks)
cricket = {"Asha", "Ravi", "Kiran", "Meena"}
football = {"Ravi", "Arjun", "Meena", "Divya"}
print(sorted(cricket & football))
print(sorted(cricket - football))
print(sorted(football - cricket))
print(sorted(football | cricket))
print(sorted(cricket ^ football))


#Question 3: Dictionary basics
product = {"name": "Laptop", "price": 55000, "stock": 12}
print(f"{product['name']} {product['price']}")
print(f"Brand: {product.get('brand', 'Unknown')}")
product['price'] = 52000
product['brand'] = "Dell"
print(product)
value = product.pop("stock")
print(value)
for key, value in product.items():
    print(f"{key}-> {value}")

#Question 4: Counting with a dictionary (6 marks)
word = list("mississippi")
counter = {}
for w in word:
    if w in counter.keys():
        counter[w] += 1
    else:
        counter[w] = 1
print(counter)

word = list("mississippi")
counter = {}
for w in word:
    counter[w] = counter.get(w, 0) + 1
print(counter)

word = list("mississippi")
counter = defaultdict(int)
for w in word:
    counter[w] += 1
print(dict(counter))

print(dict(Counter("mississippi"))) 

max_count = 0
max_letters = []
for letter, count in counter.items():
    print(f"{letter}: {count}")
    if count > max_count:
        max_count = count
        max_letters = [letter]
    elif count == max_count:
        max_letters.append(letter)
print(max_count)
print(f"Most common letters: {", ".join(max_letters)}")

max_count = max(counter.values())
max_letters = [letter for letter, count in counter.items() if count == max_count]
print(max_count)
print(f"Most common letters: {", ".join(max_letters)}")
repeated_letters = {letter for letter, count in counter.items() if count > 1}
print(repeated_letters)

#Question 5: Student gradebook (7 marks)
marks = {"Asha": 88, "Ravi": 42, "Kiran": 95, "Meena": 67, "Arjun": 35}
grades = []
for name, mark in marks.items():
    grade = 'A' if mark >= 90 else 'B' if mark >= 60 else 'C' if mark >= 40 else 'F'
    print(f"{name} {mark} {grade}")
    grades.append(grade)
print(f"Average: {sum(marks.values())/len(marks)}")
max_marks = max(marks.values())
toppers = [name for name, mark in marks.items() if mark == max_marks]
print(f"Toppers: {", ".join(toppers)} {max_marks}")
passed = {name: mark for name, mark in marks.items() if mark >= 40}
print(f"passed: {passed}")
print(f"Grades given: {sorted(set(grades))}")
#dict has one to one mapping as key and value pairs and allow only key, value pair
#it replaces existing marks of Asha with 91. for dict keys are unique