class Student:

    count = 0

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        Student.count += 1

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
    
    def __repr__(self):
        return f"Student({self.name!r}, avg={self.average():.2f})"
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.name == other.name and self.marks == other.marks
       
    def __lt__(self, other):
        return self.average() < other.average()
        
    
if __name__ == "__main__":
    student = Student("Karthik", {"math": 85, "science": 92})
    print(student.average())
    print(student.best_subject())
    print(student.passed_all(pass_mark=35))
    print(student)
    student2 = Student("Aarya", {"math": 85, "science": 92})
    student3 = Student("Naina", {"math": 85, "science": 92})
    print(Student.count)
    a = Student("Asha", {"math": 90})
    b = Student("Asha", {"math": 90})
    print(a.__eq__("Asha"))
    print(a == b)
    print(a is b)



