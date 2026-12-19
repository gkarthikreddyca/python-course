from grades import get_status, find_toppers, average, split_results, class_report, any_failed, label_all, grade_letter
marks = {"Kiran": 90, "Ravi": 38, "Anu": 20, "Meena": 60, "Karthik": 99, "Prashanthi": 99}

#Loop and print each student as Ravi: 88 PASS, using get_status.
for student, mark in marks.items():
    print(f"{student}: {mark} {get_status(mark)}")

#Print the toppers, average, passed and failed, using the functions and unpacking their returned tuples
top_mark, toppers = find_toppers(marks)
passed, failed = split_results(marks)
print(f"Toppers: {", ".join(sorted(toppers)) or "None"}")
print(f"Average Marks: {average(marks):.2f}")
print(f"Passed Students: {", ".join(sorted(passed)) or "None"}")
print(f"Failed Students: {", ".join(sorted(failed)) or "None"}")
print(f"Student with 45 pass or fail: {get_status(45, pass_range=(50,100))}")
class_report("Ravi", "Anu", Ravi=88, Anu=70)
print(sorted(marks, key=marks.get, reverse=True))
print(sorted(marks, key=lambda item: marks[item], reverse=True))
print(f"Anyone failed in class: {any_failed(marks)}")
print(f"All who passed: {label_all(marks, get_status)}")
print(f"Grades: {label_all(marks, grade_letter)}")

for name in sorted(marks, key=marks.get, reverse=True):
    print(f"{name}: {marks.get(name)}")