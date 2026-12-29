from config import PASSWORD
import mysql.connector
def issuebook():
    while True:
        try:
            con=mysql.connector.connect(host="localhost",
            user="root",password=PASSWORD,database="library")
            cur=con.cursor()
            bno=int(input("enter the book number to issue"))
            cur.execute("select * from library where bno=%s",(bno,))
            if cur.fetchone() is None:
                print("book number not exist")
            else:
                cur.execute("select * from issue_book where bno=%s",(bno,))
                if cur.fetchone() is not None:
                    print("book is already issued")
                else:
                    sname=input("enter the student name")
                    cur.execute("insert into issue_book values(%s,%s,curdate())",(bno,sname))
                    con.commit()
                    print("{} Book is issued".format(cur.rowcount))
            print("-"*50)
            ch=input("do you want to issue another Book?(y/n)")
            cur.close()
            con.close()
            if ch.lower()=="n":
                break
        except mysql.connector.Error as err:
            print("problem with mysql: ",err)
            break
        except ValueError:
            print("please enter a valid input")

def view_issued_books():
    try:
        con=mysql.connector.connect(host="localhost",
            user="root",password=PASSWORD,database="library")
        cur=con.cursor()
        cur.execute("select * from issue_book")
        for column in cur.description:
            print(column[0], end='\t\t')
        print()
        print("*"*50)
        for record in cur.fetchall():
            for val in record:
                print(val,end='\t\t')
            print()
        print("*"*50)
        cur.close()
        con.close()
    except mysql.connector.Error as err:
        print("problem with mysql: ",err)
