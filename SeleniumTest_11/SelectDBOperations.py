# select
import mysql.connector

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
    mycursor.execute("select * from student") # execute query through cursour
    for row in mycursor:
        print("No:",row[0],"Name:", row[1],"Marks:", row[2])
    mydb.close()

except:
    print("Connection Unsuccessful...")

print("Finished....")