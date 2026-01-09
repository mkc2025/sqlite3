import sqlite3

con = sqlite3.connect ("cmd.db")

vName = 'Grapes'

try:
    con.execute ("Delete from ExamResult where SName = '%s'" % (vName))
    con.commit()

    print (con.total_changes, " no. of rows affected")
except Exception as ex:
    con.rollback()
    print ("Err:", ex)

con.close ()
'''
Err: no such table: ExamResult
'''

