students = ["Ravi", "Anu", "Bob"]
print(students)
#Add "Meena" at the end, and add "Kiran" at the start.
students.append("Meena")
students.insert(0, "Kiran")
print(students)
#Remove "Bob" by value.
students.remove("Bob")
print(students)
#Print the first student, the last student (use a negative index), and the total count.
print("students[0]:", students[0])
print("students[-1]:", students[-1])
print("No of students:", len(students))
#Make a dict marks mapping each remaining student to a mark of your choice.
marks = {"Kiran": 90, "Ravi": 88, "Anu": 70, "Meena": 60}
print(marks)
#Update Anu's mark, then add a new student "Zoe" with 88.
marks["Anu"] = 75
print(marks)
marks["Zoe"] = 88
print(marks)
#Ask for a name with input(). If the name is in marks, print their mark. Otherwise print "not found", and don't let it crash.
name = input("Enter name: ").strip().title()
print(name, "marks:", marks.get(name, "Not found"))
#Loop over the dict and print each line as Ravi: 72.
#Make a tuple pass_range = (40, 100). In the same loop, print PASS or FAIL next to each mark, using the tuple's values.
marks["Kiran"] = 20
pass_range = (40, 100)
total = 0
top_mark = 0
toppers = []
passed = set()
failed = set()
for student, mark in marks.items():
    total = total + mark
    if mark > top_mark:
        top_mark = mark
        toppers = [student]
    elif mark == top_mark:
        toppers.append(student)
    status = "PASS" if pass_range[0] <= mark <= pass_range[1] else "FAIL"
    print(f"{student}: {mark} {status}")
    if status == "PASS":
        passed.add(student)
    else:
        failed.add(student)
if marks:                                  # True only if the dict has items
    print(f"Average: {total / len(marks):.2f}")
    print(f"Toppers: {", ".join(sorted(toppers))}")
    print(f"Passed: {', '.join(sorted(passed))}")
    print(f"Failed: {', '.join(sorted(failed))}")
else:
    print("No students")

attendance = ["Ravi", "Anu", "Ravi", "Zoe", "Anu", "Kiran"]
print(f"Attended: {sorted(set(attendance))}")
print(f"No of Students Attended: {len(set(attendance))}")
sports = {"Ravi", "Zoe", "Arjun"}
print(f"Passed and in sports: {sorted(passed & sports)}")
print(f"Sports person who are not in class: {sports - set(marks)}")
print(f"Combined : {sports | (set(marks))}")
if name in passed:
    print(f"{name}: passed")
elif name in failed:
    print(f"{name}: failed")
else:
    print(f"{name} Not found")

for i, a in enumerate(attendance, start=1):
    print(f"{i}: {a}")