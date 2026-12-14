import reports
import student
import database


def main():
    database.create_table()
    actions = {
        "1": student.add_student,
        "2": student.view_students,
        "3": student.search_student,
        "4": student.update_student,
        "5": student.delete_student,
        "6": reports.show_report,
    }

    while True:
        print("\n===== Student Management System =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Show report")
        print("7. Exit")
        choice = input("Enter choice (1-7): ").strip()

        if choice == "7":
            print("Goodbye!")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()