import mysql.connector
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Yelloju@2001",
        database="learners"
    )
    cursor = conn.cursor()
except mysql.connector.Error as err:
    print(f"Connection Error: {err}")
    exit(1)

def add_student(name,age,course):
    try:
        query = "insert into student(name,age,course) values (%s,%s,%s)"
        values = (name,age,course)
        cursor.execute(query, values)
        conn.commit()
        print(f"Student {name} added!")
    except mysql.connector.Error as err:
        print(f"Insert Error: {err}")
name = input("Enter student name: ")
age = int(input("Enter student age: "))
course = input("Enter course name: ")

add_student(name, age, course)
print("\nCurrent Student:")

show_student() 

cursor.close()
conn.close()