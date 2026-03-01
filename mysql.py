import pymysql 
connect=pymysql.connect(host='localhost',user='root',port=3308,password='',database="Kiran",cursorclass=pymysql.cursors.DictCursor)
qurey_execute=connect.cursor()
# print('connceted')

def create_data():
    qurey="create database if not exists Kiran"
    qurey_execute.execute(qurey)
    print("connect")
    # qurey_execute.execute("use Kiran")
# create_data()


def create_table():
    qurey="""create table clg(
    id int primary key auto_increment,
    name varchar(50),
    email_id varchar(20),
    phone_number int 
    )"""
    qurey_execute.execute(qurey)
    connect.commit()
    # print("table")
# create_table()

def insert_data(id,name,email_id,phone_number):
    qurey="insert into clg values(%s,%s,%s,%s)"
    values=(id,name,email_id,phone_number)
    qurey_execute.execute(qurey,values)
    connect.commit()
    print("print")

insert_data(3,"kkkk","pp@gmail",1234567890)
insert_data(4,"ssss","chapri@gmail",98765)