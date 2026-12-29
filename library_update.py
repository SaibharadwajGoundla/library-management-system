from config import PASSWORD
import mysql.connector

def updatebook():
    while True:
        try:
            con=mysql.connector.connect(host="localhost",
                user="root",passwd=PASSWORD,database="library")
            cur=con.cursor()
            bno=int(input("enter the book number to update"))
            cur.execute("select * from library where bno=%s",(bno,))
            if cur.fetchone() is None:
                print("book does not exist")
                continue
            price=float(input("enter the price to update"))
            if(price<0):
                print("please enter a valid price")
                continue
            pub=input("enter the publication to update")
            up="update library set price=%s,publication=%s where bno=%s"
            cur.execute(up,(price,pub,bno))
            con.commit()
            print("book record is updated")
            ch=input("do you want to update another book?(y/n)")
            if(ch.lower()=="n"):
                cur.close()
                con.close()
                break
        except mysql.connector.Error as err:
            print("problem with mysql",err)
            break
        except ValueError :
            print("dont enter invalid input")