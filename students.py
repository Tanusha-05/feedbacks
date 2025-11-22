import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()

cmd = """
    CREATE TABLE IF NOT EXISTS STUDENT(
          usn integer primary key AUTOINCREMENT,
          fullname text not null,
          branch char not null,
          CGPA integer not null,
          Semester text not null
          
        );

"""
cursor.execute(cmd)
connection.commit()

cmd="INSERT INTO STUDENT(usn,fullname,branch,CGPA,Semester)values(?,?,?,?,?);"
cursor.execute(cmd,('1001','Tanusha','AIDS','7','5'))
cursor.execute(cmd,('1002','dhrithi','AIDS','8','5'))
connection.commit()

f=cursor.execute("SELECT * FROM STUDENT").fetchall()
print(f)
connection.close()

