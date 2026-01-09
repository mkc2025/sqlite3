import sqlite3

con = sqlite3.connect ("cmdb.db")
try:
    query = "Insert into ExamResult (RNo, SName, M1, M2) values (1001, 'Apple', 56, 65.5)"
    con.execute (query)
    con.commit ()

    print(con.total_changes, " no. of rows affected")
except Exception as ex:
    con.rollback()
    print("Err:", ex)

con.close()

'''
13  no. of rows affected
'''

