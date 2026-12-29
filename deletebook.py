from config import PASSWORD
import mysql.connector


def deletebook():
    while True:
        try:
            con=mysql.connector.connect(host="localhost",
            user="root",passwd=PASSWORD,database="library")
            cur=con.cursor()
            bno=int(input("enter the book number to delete"))
            cur.execute("select * from issue_book where bno=%s",(bno,))
            if cur.fetchone() is not None:
                print("book is issued, return it before deleting")
                continue
            dquery="delete from library where bno=%s"
            cur.execute(dquery,(bno,))
            con.commit()
            if(cur.rowcount>0):
                print("{} record is deleted".format(cur.rowcount))
            else:
                print("record does not exist")
            print("*"*25)
            ch=input("do you want to delete another book?(y/n)")
            if(ch.lower()=='n'):
                cur.close()
                con.close()
                break
        except mysql.connector.DatabaseError as err:
            print("problem with mysql: ",err)
            break
        except ValueError :
            print("Dont enter invalid book number")
