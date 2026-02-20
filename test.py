class Student:
    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self.marks = marks
    def display(self):
        print(f"ID: {self.student_id}, Name: {self.name}, Marks: {self.marks}")
        
class GraduateStudent(Student):
    def __init__(self, student_id, name, marks, specialization):
        super().__init__(student_id, name, marks)
        self.specialization = specialization
    def display(self):
        print(f"ID: {self.student_id}, Name: {self.name}, Marks: {self.marks}, Specialization: {self.specialization}")
class SchoolSystem:

    def __init__(self):
        self.students = {}
    def add_student(self, student):
        if student.student_id in self.students:
            raise Exception("Student ID already exist!")
        self.students[student.student_id] = student
        print(" Student added")

    def search_student(self, student_id):
        if student_id in self.students:
            self.students[student_id].display()
        else:
            print(" Student not found")

    def update_student(self, student_id):
        if student_id not in self.students:
            print(" Student not found")
            return
        name = input("Enter your new name: ")
        marks = float(input("Enter new mark: "))

        student = self.students[student_id]

        if isinstance(student, GraduateStudent):
            specialization = input("Enter new specialize: ")
            self.students[student_id] = GraduateStudent(student_id, name, marks, specialization)
        else:
            self.students[student_id] = Student(student_id, name, marks)

        print("Student updated")

    def delete_student(self, student_id):
        if student_id not in self.students:
            raise Exception("Student ID not found")
        del self.students[student_id]
        print("Student deleted")

    def display_all(self):
        if not self.students:
            print("No student available")
        else:
            for student in self.students.values():
                student.display()

def main():
    system = SchoolSystem()

    while True:
     
        print("1 Add")
        print("2 Add Graduate ")
        print("3 Search ")
        print("4 Update ")
        print("5 Delete ")
        print("6 Display ")
        print("7 Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                sid = input("Enter ID: ")
                name = input("Enter Name: ")
                marks = float(input("Enter Mark: "))
                system.add_student(Student(sid, name, marks))

            elif choice == "2":
                sid = input("Enter ID: ")
                name = input("Enter Name: ")
                marks = float(input("Enter Mark: "))
                spec = input("Enter Specialization: ")
                system.add_student(GraduateStudent(sid, name, marks, spec))

            elif choice == "3":
                system.search_student(input("Enter ID: "))

            elif choice == "4":
                system.update_student(input("Enter ID: "))

            elif choice == "5":
                system.delete_student(input("Enter ID: "))

            elif choice == "6":
                system.display_all()

            elif choice == "7":
                print(" Exited")
                break

            else:
                print(" Invalid choice.")

        except Exception as e:
            print(f" Error: {e}")



if __name__ == "__main__":
    main()