import MySQLdb

try:
    # Connect to MySQL server (without specifying a database)
    conn = MySQLdb.connect(
        host='localhost',
        user='root',
        passwd='Rithika@09',
        port=3306
    )
    cursor = conn.cursor()
    
    # Create the database
    cursor.execute("CREATE DATABASE IF NOT EXISTS mydb")
    print("Database 'mydb' created successfully (if it didn't exist).")
    
    conn.commit()
    cursor.close()
    conn.close()

except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
