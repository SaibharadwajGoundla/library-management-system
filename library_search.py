from config import PASSWORD
import mysql.connector
def searchbook():
    while True:
        try:
            con=mysql.connector.connect(host="localhost",
            user="root",password=PASSWORD,database="library")
            cur=con.cursor()
            bname=input("enter the book name to search")
            cur.execute("select * from library where bname like %s",("%"+bname+"%",))
            records=cur.fetchall()
            if len(records)==0:
                print("no book found")
            else:
                for column in cur.description:
                    print(column[0], end='\t\t')
                print()
                print("*"*50)
                for record in records:
                    for val in record:
                        print(val,end='\t\t')
                    print()
            print("*"*50)
            ch=input("do you want to search another Book?(y/n)")
            cur.close()
            con.close()
            if ch.lower()=="n":
                break
        except mysql.connector.Error as err:
            print("problem with mysql: ",err)
            break
