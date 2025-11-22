import sqlite3

class StudentManager:
    def __init__(self, conn):
        self.conn = conn

    def add_student(self, name, age, grade, email):
        """Add a new student to the database."""
        sql = ''' INSERT INTO students(name, age, grade, email)
                  VALUES(?,?,?,?) '''
        cur = self.conn.cursor()
        cur.execute(sql, (name, age, grade, email))
        self.conn.commit()
        return cur.lastrowid

    def view_all_students(self):
        """View all students in the database."""
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM students")
        rows = cur.fetchall()
        return rows

    def update_student(self, student_id, name, age, grade, email):
        """Update a student's details."""
        sql = ''' UPDATE students
                  SET name = ? ,
                      age = ? ,
                      grade = ? ,
                      email = ?
                  WHERE id = ?'''
        cur = self.conn.cursor()
        cur.execute(sql, (name, age, grade, email, student_id))
        self.conn.commit()
        return True

    def delete_student(self, student_id):
        """Delete a student by ID."""
        sql = 'DELETE FROM students WHERE id=?'
        cur = self.conn.cursor()
        cur.execute(sql, (student_id,))
        self.conn.commit()
        return True
