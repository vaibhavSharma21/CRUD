import sqlite3
def connection():
    conn = sqlite3.connect("stdent_info.db")
    return conn

conn = connection()
cur = conn.cursor()

table = "create table if not exists tb_stu(roll int primary key,sname varchar(50),contact int)"
cur.execute(table)

def insert(*data):
    try:
        conn = connection()
        cur = conn.cursor()
        insert_querry = f"insert into tb_stu(roll,sname,contact) values({data[0]},'{data[1]}',{data[2]})"
        cur.execute(insert_querry)
        print("Record saved")
    except: 
        print("Try again!") 
    finally:  
        conn.commit()
        conn.close()

def getrecord():
    conn = connection()
    cur = conn.cursor()
    get_query =  "select * from tb_stu"    
    data = cur.execute(get_query)
    return data
    # conn.close()
    
def delete(roll):    
    conn = connection() 
    cur = conn.cursor()
    delete_querry = f"delete from tb_stu where roll= {roll}"
    cur.execute(delete_querry)
    print("Record deleted")
    conn.commit()
    

#DELETE ALL RECORD
def all_delete():   
    conn = connection()
    cur = conn.cursor() 
    cur.execute("DROP TABLE tb_stu") 
    print("deleted all")
    conn.commit()  
    conn.close()

def edit(*data):    
    conn = connection()
    cur = conn.cursor()
    edit_querry = f"update tb_stu set sname='{data[0]}',contact={data[1]} where roll={data[2]}"
    cur.execute(edit_querry)
    conn.commit()
    print("Record Edited")
    conn.close()

def search(roll): 
    conn = connection()
    cur = conn.cursor()
    search_querry = f"select * from tb_stu where roll ={roll}"
    data = cur.execute(search_querry)
    return data
    conn.close()    
     
   
 

    
