import sqlite3

con = sqlite3.connect ("cmdb.db")

try:
    con.execute ("Update ExamResult set M2 = 34.5 where RNo = 1002")
    con.commit ()

    print (con.total_changes, " no. of rows affected")
except Exception as ex:
    con.rollback()
    print ("Err:", ex)

con.close ()
'''
4  no. of rows affected
'''
