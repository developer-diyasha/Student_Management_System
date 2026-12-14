"""Simple reports about the students."""
import student_service


def show_report():
    students = student_service.get_all_students()
    if not students:
        print("No students found.")
        return

    total_age = 0
    courses = {}
    for roll, name, age, course in students:
        total_age += int(age)
        courses[course] = courses.get(course, 0) + 1

    print("\n----- Report -----")
    print(f"Total students: {len(students)}")
    print(f"Average age: {total_age / len(students):.1f}")
    print("Students in each course:")
    for course, count in sorted(courses.items()):
        print(f"  {course}: {count}")