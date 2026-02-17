import MySQLdb
try:
    conn = MySQLdb.connect(
        host='localhost',
        user='root',
        passwd='Rithika@09',
        db='mydb',
        port=3306
    )
    print("Connection successful")
    conn.close()
except Exception as e:
    import traceback
    traceback.print_exc()
