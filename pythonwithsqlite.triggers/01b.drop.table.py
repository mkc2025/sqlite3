import sqlite3

con = sqlite3.connect ("cmdb.db")

try:
    query1 = """drop table 'examresult'"""
    con.execute(query1)
    con.commit()
    print("Successfully erased new table")
except Exception as ex:
    con.rollback()
    print ("Err:", ex)

try:
    query2 = """drop trigger ExamResult_TrgIns"""
    con.execute(query2)
    con.commit()
    print("Successfully erased new table")
except Exception as ex:
    con.rollback()
    print ("Err:", ex)

try:
    query3 = """drop trigger ExamResult_TrgUpd"""
    con.execute(query3)
    con.commit()
    print("Successfully erased new table")
except Exception as ex:
    con.rollback()
    print ("Err:", ex)

con.close ()

'''
Err: no such table: examresult
Err: no such trigger: ExamResult_TrgIns
Err: no such trigger: ExamResult_TrgUpd
            OR
Successfully erased new table
Err: no such trigger: ExamResult_TrgIns
Err: no such trigger: ExamResult_TrgUpd
'''
