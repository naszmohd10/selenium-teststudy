# insert, update and delete
import mysql.connector

insert_query="insert into student values(44,'Lim',80)"
update_query="update student set sname='Adam' where sno=10;"
delete_query="delete from student where sno=44;"

try:

    #establish connection to database
    mydb = mysql.connector.connect(
        host="localhost",#can IP address
        port=3306,
        user="root",
        passwd="root",
        database="mydb"
    )
    mycursor = mydb.cursor() # create cursour
    mycursor.execute(delete_query) # execute query through cursour
    mydb.commit() # commit transaction
    mydb.close()

except:
    print("Connection Unsuccessful...")

print("Finished....")