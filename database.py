import mysql.connector

def get_connection():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_MYSQL_PASSWORD",
        database="mediguard",
        port=3306
    )

    return mydb