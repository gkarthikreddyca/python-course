from dataclasses import dataclass

from dataclasses import dataclass, field

@dataclass
class StudentDC:
    name: str
    marks: dict 
    count = 0

    def __post_init__(self):
        StudentDC.count += 1

    def average(self):
        return sum(self.marks.values())/len(self.marks) if self.marks else 0

    def best_subject(self):
        if self.marks:
            best_subject = max(self.marks, key=lambda item: self.marks[item])
            return (best_subject, self.marks[best_subject])
        return(None, 0)
    
    def passed_all(self, pass_mark=40):
        return all(mark >= pass_mark for mark in self.marks.values())
    
    def __str__(self):
        return f"{self.name}: avg {self.average():.2f}"
       
    def __lt__(self, other):
        return self.average() < other.average()
        
    
if __name__ == "__main__":
    student = StudentDC("Karthik", {"math": 85, "science": 92})
    print(student.average())
    print(student.best_subject())
    print(student.passed_all(pass_mark=35))
    print(student)
    student2 = StudentDC("Aarya", {"math": 30, "science": 40})
    student3 = StudentDC("Naina", {"math": 60, "science": 70})
    print(StudentDC.count)
    a = StudentDC("Asha", {"math": 90})
    b = StudentDC("Asha", {"math": 90})
    print(a.__eq__("Asha"))
    print(a == b)
    print(a is b)
    print([student, student2, student3])
    print(sorted([student, student2, student3]))
    print(max([student, student2, student3]))



