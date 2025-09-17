'''🐍 Python Functions

Add a new task

Mark a task as completed

Show all tasks

Delete a task '''

import mysql.connector
try:
    conn = mysql.connector.connect(
        host = "localhost",
        user = 'root',
        password = "Yelloju@2001",
        database = "learners"

    )
    cursor = conn.cursor()
except mysql.connector.Error as err:
    print(f"connection Error : {err}")
    exit(1)

def add_task(task):
    query = "insert into tasks(task) values (%s)"
    cursor.execute(query,(task,))
    conn.commit()
    print(f"task added : {task}")

def complete_task(id):
    query = "update tasks set status = 'completed' where id = %s "
    cursor.execute(query, (id,))
    if cursor.rowcount > 0 :
        conn.commit()
        print(f" task {id} is marked as completed.")
    else:
        print(f"task{id} not found.")

def show_task():
    query = "select * from tasks"
    cursor.execute(query)
    tasks = cursor.fetchall()
    print("\ntasks:")
    for t in tasks:
        print(f"id : {t[0]} | task : {t[1]} | status : {t[2]}")

def delete_task(id):
    query = "delete from tasks where id  = %s"
    cursor.execute(query,(id,))
    if cursor.rowcount > 0 :
        conn.commit()
        print(f"{id} is detected")
    else:
        print(f"{id} is not found")


'''add_task("select people")
add_task("complete to do list")
add_task("21 day challenge")
show_task()

complete_task(2)
delete_task(1)
show_task()'''

delete_task(4)
delete_task(5)
delete_task(6)
show_task()

cursor.close()
conn.close()
