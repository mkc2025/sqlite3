import sqlite3

vName=str(input("Enter Student name: ")) 
vM1=float (input("Enter Mark-1: "))
vM2=float (input("Enter Mark-2: ")) 

con=sqlite3.connect("cmdb.db")

try:
    query= "Insert into ExamResult (SName, M1, M2) values ('Banana', 65.5, 56), ('Orange', 45, 54.5)"
    con.execute(query)
    con.commit()

    print(con.total_changes, " no. of rows affected")
except Exception as ex:
    con.rollback()
    print("Err:", ex)
con.close()
'''
Enter Student name: Grapes
Enter Mark-1: 98.0
Enter Mark-2: 20
60  no. of rows affected
'''

