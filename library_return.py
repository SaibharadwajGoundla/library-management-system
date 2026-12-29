from config import PASSWORD
import mysql.connector
def returnbook():
    while True:
        try:
            con=mysql.connector.connect(host="localhost",
            user="root",password=PASSWORD,database="library")
            cur=con.cursor()
            bno=int(input("enter the book number to return"))
            cur.execute("delete from issue_book where bno=%s",(bno,))
            con.commit()
            if cur.rowcount>0:
                print("{} Book is returned".format(cur.rowcount))
            else:
                print("this book is not issued")
            print("-"*50)
            ch=input("do you want to return another Book?(y/n)")
            cur.close()
            con.close()
            if ch.lower()=="n":
                break
        except mysql.connector.Error as err:
            print("problem with mysql: ",err)
            break
        except ValueError:
            print("please enter a valid input")
