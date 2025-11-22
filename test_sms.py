import os
import sqlite3
from database import create_connection, create_table
from student import StudentManager

def test_sms():
    db_file = "test_students.db"
    if os.path.exists(db_file):
        os.remove(db_file)
    
    conn = sqlite3.connect(db_file)
    create_table(conn)
    manager = StudentManager(conn)

    print("Testing Add Student...")
    manager.add_student("John Doe", 20, "A", "john@example.com")
    
    print("\nTesting View Students...")
    manager.view_all_students()

    print("\nTesting Update Student...")
    # Assuming ID 1 is assigned to John Doe
    manager.update_student(1, "John Smith", 21, "A+", "john.smith@example.com")
    manager.view_all_students()

    print("\nTesting Delete Student...")
    manager.delete_student(1)
    manager.view_all_students()

    conn.close()
    if os.path.exists(db_file):
        os.remove(db_file)
    print("\nVerification Complete!")

if __name__ == "__main__":
    test_sms()
