class Student:
    def __init__(self, student_id: str, name: str):
        self.student_id = student_id.strip()
        self.name = name.strip()
        self._grades = {} 

    def add_grade(self, course_code: str, score: float):
        if not (0 <= score <= 100):
            raise ValueError(f"Invalid score ({score}). Score must be between 0 and 100.")
        self._grades[course_code.strip().upper()] = float(score)

    def get_average(self) -> float:
        if not self._grades:
            return 0.0
        return sum(self._grades.values()) / len(self._grades)

    def get_grade(self, course_code: str):
        return self._grades.get(course_code.strip().upper())

    def __repr__(self) -> str:
        return f"ID: {self.student_id} | {self.name} | GPA Avg: {self.get_average():.1f}%"


class Course:
    def __init__(self, course_code: str, title: str):
        self.course_code = course_code.strip().upper()
        self.title = title.strip()
        self.enrolled_students = []  # Stores Student instances

    def enroll_student(self, student: Student) -> bool:
        if any(s.student_id == student.student_id for s in self.enrolled_students):
            return False
        self.enrolled_students.append(student)
        return True

    def get_class_average(self) -> float:
        grades = [
            s.get_grade(self.course_code)
            for s in self.enrolled_students
            if s.get_grade(self.course_code) is not None
        ]
        if not grades:
            return 0.0
        return sum(grades) / len(grades)

    def __repr__(self) -> str:
        return (
            f"{self.course_code}: {self.title} "
            f"(Enrolled: {len(self.enrolled_students)} | Class Avg: {self.get_class_average():.1f}%)"
        )


class StudentManager:
    def __init__(self):
        self.students = {} 
        self.courses = {}   

    def add_student(self, student_id: str, name: str):
        student_id = student_id.strip()
        if not student_id or not name.strip():
            raise ValueError("Student ID and name cannot be empty.")
        if student_id in self.students:
            raise ValueError(f"Student ID '{student_id}' already exists.")
        self.students[student_id] = Student(student_id, name)

    def create_course(self, course_code: str, title: str):
        code = course_code.strip().upper()
        if not code or not title.strip():
            raise ValueError("Course code and title cannot be empty.")
        if code in self.courses:
            raise ValueError(f"Course '{code}' already exists.")
        self.courses[code] = Course(code, title)

    def enroll_student_in_course(self, student_id: str, course_code: str):
        student = self.students.get(student_id.strip())
        course = self.courses.get(course_code.strip().upper())

        if not student:
            raise KeyError(f"Student ID '{student_id}' not found.")
        if not course:
            raise KeyError(f"Course '{course_code}' not found.")
        if not course.enroll_student(student):
            raise ValueError(f"{student.name} is already enrolled in {course.course_code}.")

    def record_grade(self, student_id: str, course_code: str, score: float):
        student = self.students.get(student_id.strip())
        course = self.courses.get(course_code.strip().upper())

        if not student:
            raise KeyError(f"Student ID '{student_id}' not found.")
        if not course:
            raise KeyError(f"Course '{course_code}' not found.")
        if student not in course.enrolled_students:
            raise ValueError(f"{student.name} must be enrolled in {course.course_code} before grading.")

        student.add_grade(course.course_code, score)

    def get_top_student(self):
        graded_students = [s for s in self.students.values() if s._grades]
        if not graded_students:
            return None
        return max(graded_students, key=lambda s: s.get_average())


def run_cli():
    manager = StudentManager()

    while True:
        print("\n=== UNIVERSITY REGISTRAR: STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add New Student")
        print("2. Create New Course")
        print("3. Enroll Student in Course")
        print("4. Record Student Grade")
        print("5. View All Students")
        print("6. View All Courses & Class Averages")
        print("7. View Highest-Performing Student")
        print("8. Exit")

        choice = input("\nSelect an option (1-8): ").strip()

        try:
            if choice == "1":
                sid = input("Enter Student ID (e.g., S101): ")
                name = input("Enter Student Full Name: ")
                manager.add_student(sid, name)
                print(f"Student '{name.strip()}' added.")

            elif choice == "2":
                code = input("Enter Course Code (e.g., CS101): ")
                title = input("Enter Course Title: ")
                manager.create_course(code, title)
                print(f"Course '{code.strip().upper()}' created.")

            elif choice == "3":
                sid = input("Enter Student ID: ")
                code = input("Enter Course Code: ")
                manager.enroll_student_in_course(sid, code)
                print("Enrollment successful.")

            elif choice == "4":
                sid = input("Enter Student ID: ")
                code = input("Enter Course Code: ")
                score = float(input("Enter Numeric Score (0-100): "))
                manager.record_grade(sid, code, score)
                print("Grade recorded successfully.")

            elif choice == "5":
                print("\n--- REGISTERED STUDENTS ---")
                if not manager.students:
                    print("No students registered yet.")
                for student in manager.students.values():
                    print(student)

            elif choice == "6":
                print("\n--- COURSES & AVERAGES ---")
                if not manager.courses:
                    print("No courses created yet.")
                for course in manager.courses.values():
                    print(course)

            elif choice == "7":
                top_student = manager.get_top_student()
                if top_student:
                    print(f"\nTop Performer -> {top_student}")
                else:
                    print("\nNo graded students available yet.")

            elif choice == "8":
                print("Exiting Student Management System. Goodbye!")
                break

            else:
                print("Invalid option. Please enter a number between 1 and 8.")

        except ValueError as ve:
            print(f"Validation Error: {ve}")
        except KeyError as ke:
            print(f"Lookup Error: {ke.args[0]}")


if __name__ == "__main__":
    run_cli()
    