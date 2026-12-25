class Student:
    def __init__(self, name, student_id, department):
        self.name = name
        self.student_id = student_id
        self.department = department

    def display_info(self):
        return (
            f"Name: {self.name}\n"
            f"Student ID: {self.student_id}\n"
            f"Department: {self.department}"
        )


if __name__ == "__main__":
    student = Student("Ali", "1001", "Computer Science")
    print(student.display_info())

