import sqlite3

# 1. SETUP DATABASE (Explain this as your 'Data Layer')
def init_db():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS students 
                      (id INTEGER PRIMARY KEY, name TEXT, roll_no TEXT, grade TEXT)''')
    conn.commit()
    conn.close()

# 2. CRUD OPERATIONS (The 'Logic Layer')
def add_student(name, roll, grade):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, roll_no, grade) VALUES (?, ?, ?)", (name, roll, grade))
    conn.commit()
    conn.close()
    print("Student added successfully!")

def view_students():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Roll: {row[2]} | Grade: {row[3]}")
    conn.close()

# 3. MAIN MENU (The 'Interface Layer')
def main():
    init_db()
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student\n2. View All\n3. Exit")
        choice = input("Enter choice: ")
        
        if choice == '1':
            name = input("Name: ")
            roll = input("Roll No: ")
            grade = input("Grade: ")
            add_student(name, roll, grade)
        elif choice == '2':
            view_students()
        elif choice == '3':
            break

if __name__ == "__main__":
    main()