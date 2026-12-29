from config import PASSWORD
import mysql.connector
def addbook():
    while True:
        try:
            con=mysql.connector.connect(host="localhost",
            user="root",password=PASSWORD,database="library")
            cur=con.cursor()
            bno=int(input("enter the book number"))
            bname=input("enter the book name")
            price=float(input("enter the book price"))
            if(price<0):
                print("please enter a valid price")
                continue
            pub=input("enter the book publisher")
            cur.execute("insert into library values(%s,%s,%s,%s)",(bno,bname,price,pub))
            con.commit()
            print("{} Book is added".format(cur.rowcount))
            print("--------------------------------------------------")
            ch=input("do you want to ADD another Book?(y/n)")
            if ch.lower()=="n":
                cur.close()
                con.close()
                break
        except mysql.connector.DatabaseError as err:
            print("problem with mysql: ",err)
            break;
        except ValueError:
            print("please enter a valid input")

