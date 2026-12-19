def get_status(mark, pass_range=(40, 100)):
    if pass_range[0] <= mark <= pass_range[1]:
        return "PASS"
    else:
        return "FAIL"

def grade_letter(mark):
    return "A" if mark >=80 else "B" if mark >=60 else "C"

    
#find_toppers(marks) returns a tuple (top_mark, toppers), where toppers is a list of everyone with the top mark.
def find_toppers(marks):
    top_mark = 0
    toppers = []
    for student, mark in marks.items():
        if mark > top_mark:
            top_mark = mark
            toppers = [student]
        elif mark == top_mark:
            toppers.append(student)
    return top_mark, toppers

def average(marks):
    return sum(marks.values())/len(marks) if marks else 0

#Add class_report(*names, **marks_by_name) that prints a header with all the names, 
# then each name and mark from the kwargs. Call it like class_report("Ravi", "Anu", Ravi=88, Anu=70)
def class_report(*names, **marks_by_name):
    print(f"Class: {", ".join(names)}")
    for name, mark in marks_by_name.items():
        print(f"{name}: {mark}")

def any_failed(marks):
    return any(get_status(mark) == "FAIL" for mark in marks.values())
    
def label_all(marks, rule):
    return {name: rule(mark) for name, mark in marks.items()}
          

#split_results(marks, pass_range=(40, 100)) returns two sets, (passed, failed). It should call get_status internally.

def split_results(marks, pass_range=(40, 100)):
    passed = set()
    failed = set()
    for student, mark in marks.items():
        if get_status(mark, pass_range) == "PASS":
            passed.add(student)
        else:
            failed.add(student)
    return passed, failed



if __name__ == "__main__":
    print(f"{get_status(90, (20,80))}")
    print(f"{find_toppers({"Kiran": 90, "Ravi": 88, "Anu": 70, "Meena": 60})}")
    print(f"{find_toppers({})}")
    print(f"{average({"Kiran": 90, "Ravi": 88, "Anu": 70, "Meena": 60})}")
    print(f"{average({})}")
    print(f"{split_results({"Kiran": 90, "Ravi": 88, "Anu": 20, "Meena": 60})}")