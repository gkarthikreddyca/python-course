#Question 1: Indexing and slicing (5 marks)
cities = ["Delhi", "Mumbai", "Chennai", "Kolkata", "Pune", "Jaipur"]
print(f"{cities[0]} {cities[-1]}")
print(cities[-2])
print(cities[0:3])
print(cities[::-1])

#Question 2: Changing a list (6 marks)
tasks = ["read", "code"]
tasks.append("test")
print(tasks)
tasks.insert(0, "plan")
print(tasks)
tasks.extend(["deploy", "review"])
print(tasks)
tasks.remove("test")
print(tasks)
popped = tasks.pop()
print(f"Popped: {popped}")
print(sorted(tasks))
print(f"Total tasks: {len(tasks)}")

#Question 3: Lists with loops (6 marks)
count = int(input("How many numbers you want to enter: "))
numbers = []
for n in range(1, count+1):
    number = int(input(f"Enter number {n}: "))
    numbers.append(number)
print(f"Numbers: {numbers}")
evens = [n for n in numbers if n % 2 == 0]
print(f"Even: {evens}")
odds = [n for n in numbers if n % 2 != 0]
print(f"Odd: {odds}")
largest_number = numbers[0]  #max(numbers)
for n in numbers:
    if n > largest_number:
        largest_number = n
print(f"Largest number: {largest_number}")


#Question 4: Tuples (5 marks)
rgb = (255, 128, 0)
r, g, b = rgb
print(f"Red: {r}")
print(f"Green: {g}")
print(f"Blue: {b}")
#Tuple is immutable, so we can't change or append or remove
#rgb[0] = 100 #TypeError: 'tuple' object does not support item assignment
a, b = 10, 20
a, b = b, a
print(f"a = {a}, b = {b}")
marks = (90, 85, 90, 70, 90)
print(f"90 appears {marks.count(90)} times")
print(f"70 is at index {marks.index(70)}")
marks_list = list(marks)
marks_list.append(100)
print(tuple(marks_list))

#Question 5: Student report (8 marks)
students = [("Asha", 88), ("Ravi", 42), ("Kiran", 95), ("Meena", 67), ("Arjun", 35)]
passed_count = 0
pass_list = []
total_marks = 0
topper = students[0]
for name, mark in students:
    total_marks += mark
    if mark >= 40:
        passed_count += 1
        pass_list.append(name)
        print(f"{name} {mark} Pass")
    else:
        print(f"{name} {mark} Fail")
    if mark > topper[1]:
        topper = (name, mark)
print(f"Passed {passed_count} out of {len(students)}")
print(f"Average: {total_marks/len(students):.1f}")
print(f"Topper: {topper[0]} {topper[1]}")
print(f"Pass list: {pass_list}")
pass_list = [name for name, mark in students if mark >= 40]
print(f"Pass list using list comprehension: {pass_list}")
#Students is a list because we can add or remove students, student is a tuple so no one can update student details
#if both are tuples we can't add or remove students
same_list = students  #Any update to same_list will update original students  also
same_list.append(("Divya", 78))
print(students)