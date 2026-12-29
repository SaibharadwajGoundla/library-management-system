from config import PASSWORD
import mysql.connector
def setup_database():
    try:
        con=mysql.connector.connect(host="localhost",
            user="root",password=PASSWORD)
        cur=con.cursor()
        cur.execute("create database if not exists library")
        cur.execute("use library")
        cur.execute("create table if not exists library(bno int primary key,bname varchar(100),price float,publication varchar(100))")
        cur.execute("create table if not exists issue_book(bno int primary key,sname varchar(100),issue_date date)")
        con.commit()
        print("database is ready")
        cur.close()
        con.close()
    except mysql.connector.Error as err:
        print("problem with mysql: ",err)

if __name__=="__main__":
    setup_database()
