import sqlite3

# Connect to sqlite3
connection = sqlite3.connect("studentdb")

# Create a cursor object to insert record and create table
cursor = connection.cursor()

# Create table
table_info="""
create table STUDENT(ID VARCHAR(25) PRIMARY KEY, NAME VARCHAR(25),CLASS VARCHAR(25),
SECTION VARCHAR(25), MARKS INT
)
"""

table_info2="""
create table STUDENT_AGE(ID VARCHAR(25) PRIMARY KEY,AGE INT, FOREIGN KEY(ID) REFERENCES STUDENT(ID)
)
"""

table_info3="""
create table ADDRESS(ADDRESS_ID VARCHAR(25) PRIMARY KEY, ADDRESS VARCHAR(25), FOREIGN KEY(ADDRESS_ID) REFERENCES STUDENT(ID)
)
"""

cursor.execute(table_info)
cursor.execute(table_info2)
cursor.execute(table_info3)

# insert some records

cursor.execute("""Insert Into STUDENT Values("1","Nawaz","Data Science","A",90)""")
cursor.execute("""Insert Into STUDENT Values("2","Arifa","Data Science","B",100)""")
cursor.execute("""Insert Into STUDENT Values("3","Ivan","Devops","A",96)""")
cursor.execute("""Insert Into STUDENT Values("4","Rayyan","Devops","B",86)""")
cursor.execute("""Insert Into STUDENT Values("5","Armaan","Devops","A",93)""")

cursor.execute("""Insert Into STUDENT_AGE Values("1",31)""")
cursor.execute("""Insert Into STUDENT_AGE Values("2",31)""")
cursor.execute("""Insert Into STUDENT_AGE Values("3",7)""")
cursor.execute("""Insert Into STUDENT_AGE Values("4",8)""") 
cursor.execute("""Insert Into STUDENT_AGE Values("5",11)""")

cursor.execute("""Insert Into ADDRESS Values("1","Uluberia")""")
cursor.execute("""Insert Into ADDRESS Values("2","Bagnan")""")
cursor.execute("""Insert Into ADDRESS Values("3","Howrah")""")
cursor.execute("""Insert Into ADDRESS Values("4","Kolkata")""") 
cursor.execute("""Insert Into ADDRESS Values("5","New Town")""")

# Display the records
print("The Inserted records are")
data=cursor.execute("""Select * from STUDENT""")
for row in data:
    print(row)

data2=cursor.execute("""Select * from STUDENT_AGE""")
for row in data2:
    print(row)

data3=cursor.execute("""Select * from ADDRESS""")
for row in data3:
    print(row)

# Commit your changes to DB
connection.commit()
connection.close()


