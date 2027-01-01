import psycopg as psy
def search(choice,value=""):
    conn=psy.connect(dbname='resume_parser',user='postgres',password='root',host='localhost',port='5432')
    cur=conn.cursor()
    if choice=="all":
        query='select * from candidates;'
        cur.execute(query)
    elif choice=="name":
        query='select * from candidates where name ilike %s;'
        cur.execute(query,("%"+value+"%",))
    elif choice=="email":
        query='select * from candidates where email ilike %s;'
        cur.execute(query,("%"+value+"%",))
    elif choice=="skills":
        query='select * from candidates where skill ilike %s;'
        cur.execute(query,("%"+value+"%",))
    result=cur.fetchall()
    cur.close()
    conn.close()
    return result

