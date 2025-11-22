import sys
from database import create_connection, create_table
from student import StudentManager

def main():
    database = "students.db"

    # Create a database connection
    conn = create_connection()

    if conn is not None:
        # Create table
        create_table(conn)
        
        # Initialize StudentManager
        manager = StudentManager(conn)

        while True:
            print("\n--- Student Management System ---")
            print("1. Add Student")
            print("2. View All Students")
            print("3. Update Student")
            print("4. Delete Student")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ")

            if choice == '1':
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
                grade = input("Enter Grade: ")
                email = input("Enter Email: ")
                manager.add_student(name, age, grade, email)

            elif choice == '2':
                manager.view_all_students()

            elif choice == '3':
                student_id = int(input("Enter Student ID to update: "))
                name = input("Enter New Name: ")
                age = int(input("Enter New Age: "))
                grade = input("Enter New Grade: ")
                email = input("Enter New Email: ")
                manager.update_student(student_id, name, age, grade, email)

            elif choice == '4':
                student_id = int(input("Enter Student ID to delete: "))
                manager.delete_student(student_id)

            elif choice == '5':
                print("Exiting...")
                break
            else:
                print("Invalid choice. Please try again.")
        
        conn.close()
    else:
        print("Error! cannot create the database connection.")

if __name__ == '__main__':
    main()
