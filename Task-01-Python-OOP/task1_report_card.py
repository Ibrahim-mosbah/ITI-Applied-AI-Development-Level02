class Course:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade


class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []

    def add_course(self, name, grade):
        if grade < 0 or grade > 100:
            return 'Invalid grade'
        self.courses.append(Course(name, grade))
        return 'Added'

    def gpa(self):
        total = 0
        for c in self.courses:
            total += c.grade
        return total / len(self.courses)

    def best_course(self):
        best = self.courses[0]
        for c in self.courses:
            if c.grade > best.grade:
                best = c
        return best.name


if __name__ == '__main__':
    s = Student("Ali")
    s.add_course("Python", 90)
    s.add_course("Math", 70)
    s.add_course("DB", 85)

    print(f"GPA = {round(s.gpa(), 1)}")
    print(f"Best course = {s.best_course()}")
    print(f"Courses = {len(s.courses)}")
