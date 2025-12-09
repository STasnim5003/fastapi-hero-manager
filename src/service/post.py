import psycopg2

# Connect to my database
conn = psycopg2.connect(
    host="localhost",
    database="school",
    user="postgres",
    password="sadia507703"
)

cur = conn.cursor()

# Create table (if not created already)
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE,
    age INT,
    grade VARCHAR(10)
)
""")
conn.commit()

cur = conn.cursor()

# CLEAR the table before inserting anything
cur.execute("TRUNCATE TABLE students RESTART IDENTITY")
conn.commit()

# Insert sample data
cur.execute("INSERT INTO students (name, age, grade) VALUES (%s, %s, %s)", ("Alice", 15, "10th"))
conn.commit()

cur.execute("INSERT INTO students (name, age, grade) values (%s, %s, %s)",("toma", 15 ,"10th") )
conn.commit()

# Query data
cur.execute("SELECT * FROM students")
rows = cur.fetchall()
for row in rows:
    print(row)

# Close connection
cur.close()
conn.close()