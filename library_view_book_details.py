from config import PASSWORD
import mysql.connector
def view_book_alldetails():
    try:
        con=mysql.connector.connect(host="localhost",
            user="root",passwd=PASSWORD,database="library")
        cur=con.cursor()
        cur.execute("select * from library")
        for column in cur.description:
            print(column[0], end='\t\t')
        print()
        print("*" * 50)
        records=cur.fetchall()
        for record in records:
            for val in record:
                print(val,end='\t\t')
            print()
        print("*"*50)
        cur.close()
        con.close()
    except mysql.connector.Error as error:
        print("problem with mysql", error)
def view_book_details():
    try:
        con=mysql.connector.connect(host="localhost",
            user="root",passwd=PASSWORD,database="library")
        cur=con.cursor()
        bno=int(input("enter book number"))
        cur.execute("select * from library where bno=%s",(bno,))
        records=cur.fetchone()
        if(records==None):
            print("book number not exist")
        else:
            for column in cur.description:
                print(column[0], end='\t\t')
            print()
            print("*" * 50)
            for record in records:
                print(record, end='\t\t')
            print()
        print("*"*50)
        cur.close()
        con.close()
    except mysql.connector.Error as error:
        print("problem with mysql", error)
    except ValueError:
        print("please enter a valid book number")
