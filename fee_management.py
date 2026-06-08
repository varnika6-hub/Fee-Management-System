#CONNECT DATABASE#
import mysql.connector

passwd=str(input("Enter database password:"))
myconn=mysql.connector.connect(host="localhost",
                               user="root",
                               password=passwd)

#USE DATABASE IF EXIST#
cursor1=myconn.cursor()
cursor1.execute("show databases")
data=cursor1.fetchall()

datal=[]
for i in data:
    datal.append(i[0])

if 'myschool' in datal:
    cursor1.execute('use myschool')

#CREATE DATABASE IF DOES NOT EXIST#
else:
    cursor1.execute('create database myschool')
    cursor1.execute('use myschool')

#CREATING PRIMARY_STUDENTS TABLE#
cursor1.execute("""
create table if not exists primary_students(
Unique_id int(17) primary key,
Student_name varchar(20) not null,
Admission_no int(7) not null,
Class varchar(5) not null,
DOB varchar(12))
""")

#CREATING SECONDARY_STUDENTS TABLE#
cursor1.execute("""
create table if not exists secondary_students(
Unique_id int(17) primary key,
Student_name varchar(20) not null,
Admission_no int(7) not null,
Class varchar(5) not null,
DOB varchar(12))
""")

#CREATING STUDENT FEES TABLE#
cursor1.execute("""
create table if not exists student_fees(
Unique_id int(17) primary key,
Tution_fees int(5) not null,
VVN int(5) not null,
Computer_fees int(5) not null,
late_fee int(5),
Total int(5) not null)
""")

#CREATING MONTHLYFEE_STATUS TABLE#
cursor1.execute("""
create table if not exists monthlyfee_status(
Unique_id int(17) primary key,
Apr_Jun varchar(10) not null,
Jul_Sept varchar(10) not null,
Oct_Dec varchar(10) not null,
Jan_Mar varchar(10) not null)
""")

myconn.commit()

#CREATING FUNCTIONS FOR OPTIONS#

def AddStudent():

    n=input("enter name of student:")
    u=input("enter unique id no. of student:")
    a=input("enter admission no. of student:")
    cl=input("enter class of student:")
    d=input("enter date of birth of student:")

    c=int(input("""student from
1.Primary
2.Secondary"""))

    data2=(u,n,a,cl,d)

    if c==1:
        sql='insert into primary_students values(%s,%s,%s,%s,%s)'
        cursor1.execute(sql,data2)
        myconn.commit()
        print("Data inserted successfully")

    if c==2:
        sql='insert into secondary_students values(%s,%s,%s,%s,%s)'
        cursor1.execute(sql,data2)
        myconn.commit()
        print("Data inserted successfully")


def Payfees():

    u=input("enter unique id no. of student:")
    t=int(input("enter tution fees amount:"))
    v=int(input("enter VVN amount:"))
    co=int(input("enter computer fees amount:"))
    l=int(input("enter late fees amount:"))

    to=int(t+v+co+l)

    p="paid"

    data3=(u,t,v,co,l,to)

    sql='insert into student_fees values(%s,%s,%s,%s,%s,%s)'
    cursor1.execute(sql,data3)
    myconn.commit()

    data4=(u,p,p,p,p)

    sql='insert into monthlyfee_status values(%s,%s,%s,%s,%s)'
    cursor1.execute(sql,data4)
    myconn.commit()

    print("Fees paid successfully")


def Display():

    a=int(input("""which table to show
1.Primary_student
2.Secondary_student
3.Student_fees
4.Monthlyfee_status"""))

    if a==1:
        sql='select * from primary_students'
        cursor1.execute(sql)
        b=cursor1.fetchall()

        for i in b:
            print("Primary_students")
            print('Unique ID:',i[0],
                  'Student Name:',i[1],
                  'Admission No.:',i[2],
                  'Class:',i[3],
                  'DOB:',i[4])

    if a==2:
        sql='select * from secondary_students'
        cursor1.execute(sql)
        b=cursor1.fetchall()

        for i in b:
            print("Secondary_students")
            print('Unique ID:',i[0],
                  'Student Name:',i[1],
                  'Admission No.:',i[2],
                  'Class:',i[3],
                  'DOB:',i[4])

    if a==3:
        sql='select * from student_fees'
        cursor1.execute(sql)
        b=cursor1.fetchall()

        for i in b:
            print("Student_fees")
            print('Unique ID:',i[0],
                  'Tution Fees:',i[1],
                  'VVN:',i[2],
                  'Computer Fees:',i[3],
                  'Late Fee:',i[4],
                  'Total:',i[5])

    if a==4:
        sql='select * from monthlyfee_status'
        cursor1.execute(sql)
        b=cursor1.fetchall()

        for i in b:
            print("Monthlyfee_status")
            print('Unique ID:',i[0],
                  'Apr-Jun:',i[1],
                  'Jul-Sept:',i[2],
                  'Oct-Dec:',i[3],
                  'Jan-Mar:',i[4])


def DelStudent():

    u=input("enter unique id no. of student:")

    c=int(input("""student from
1.Primary
2.Secondary"""))

    if c==1:
        sql='delete from primary_students where unique_id=(%s)'
        cursor1.execute(sql,(u,))
        myconn.commit()
        print("Data deleted successfully")

    if c==2:
        sql='delete from secondary_students where unique_id=(%s)'
        cursor1.execute(sql,(u,))
        myconn.commit()
        print("Data deleted successfully")


def UpStudent():

    d=int(input("""enter data to be updated:
1.Name
2.DOB
3.Class"""))

    f=input("enter data that should appear after update:")

    a=int(input("""student from
1.Primary_student
2.Secondary_student"""))

    u=input("enter unique id of student to be updated:")

    data5=(f,u)

    if a==1:

        if d==1:
            sql='update primary_students set Student_name=(%s) where unique_id=(%s)'
            cursor1.execute(sql,data5)
            myconn.commit()

        if d==2:
            sql='update primary_students set DOB=(%s) where unique_id=(%s)'
            cursor1.execute(sql,data5)
            myconn.commit()

        if d==3:
            sql='update primary_students set Class=(%s) where unique_id=(%s)'
            cursor1.execute(sql,data5)
            myconn.commit()

    if a==2:

        if d==1:
            sql='update secondary_students set Student_name=(%s) where unique_id=(%s)'
            cursor1.execute(sql,data5)
            myconn.commit()

        if d==2:
            sql='update secondary_students set DOB=(%s) where unique_id=(%s)'
            cursor1.execute(sql,data5)
            myconn.commit()

        if d==3:
            sql='update secondary_students set Class=(%s) where unique_id=(%s)'
            cursor1.execute(sql,data5)
            myconn.commit()

    print("Data updated successfully")


def ViewStudent():

    c=int(input("""student from
1.Primary
2.Secondary"""))

    u=input("enter unique id no. of student:")

    if c==1:
        sql='select * from primary_students where unique_id=(%s)'
        cursor1.execute(sql,(u,))
        b=cursor1.fetchall()

        for i in b:
            print('Unique ID:',i[0],
                  'Student Name:',i[1],
                  'Admission No.:',i[2],
                  'Class:',i[3],
                  'DOB:',i[4])

    if c==2:
        sql='select * from secondary_students where unique_id=(%s)'
        cursor1.execute(sql,(u,))
        b=cursor1.fetchall()

        for i in b:
            print('Unique ID:',i[0],
                  'Student Name:',i[1],
                  'Admission No.:',i[2],
                  'Class:',i[3],
                  'DOB:',i[4])


def ViewTotal():

    u=input("enter unique id no. of student:")

    sql='select * from student_fees where unique_id=(%s)'
    cursor1.execute(sql,(u,))
    b=cursor1.fetchall()

    for i in b:
        print("total fees:",i[5])


#CREATING MAIN MENU CODE#

print("""
-----------------------------------------------------------------------
                    KENDRIYA VIDYALAYA AGCR COLONY
-----------------------------------------------------------------------

                    FEE MANAGEMENT SYSTEM PORTAL

1. Add Student                          5. Delete Student
2. Pay Fees of Student                  6. Update Student
3. Display Table                        7. View Student details
4. View Total Fees
""")

t='1'

while t=='1':

    ch=int(input("enter a choice:"))

    if ch==1:
        AddStudent()

    if ch==2:
        Payfees()

    if ch==3:
        Display()

    if ch==4:
        ViewTotal()

    if ch==5:
        DelStudent()

    if ch==6:
        UpStudent()

    if ch==7:
        ViewStudent()

    t=input("""Do you want to continue:
1.Yes
2.No
""")