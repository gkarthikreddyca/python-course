from collections import defaultdict
from school import Student
from utils import grade_letter


class Classroom:
    def __init__(self):
        self.students = []            # list of Student objects

    def add(self, student: Student):
        self.students.append(student)

    def toppers(self):
        if not self.students: return ""
        best_average_student = max(self.students, key=lambda item: item.average())
        toppers_list = [student.name for student in self.students if student.average() == best_average_student.average()]
        return ", ".join(toppers_list)
    
    def by_grade(self):
        gradings = defaultdict(list)
        for student in self.students:
            gradings[grade_letter(student.average())].append(student.name)
        return dict(gradings)
    
    def __contains__(self, name):
        return any(student.name == name for student in self.students)
    
    def __len__(self):
        return len(self.students)

if __name__ == "__main__":
    room = Classroom()
    room.add(Student("Asha", {"math": 90, "science": 95}))
    room.add(Student("Ravi", {"math": 70, "science": 80}))
    room.add(Student("Saanvi", {"math": 91, "science": 94}))
    print(room.toppers())
    print(room.by_grade())
    print(room.students)
    print(sorted(room.students))
    print(max(room.students))
    print("Asha" in room)
    print(len(room))