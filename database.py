import psycopg as psy
def save(d):
    conn=psy.connect(dbname='',user='',password='',host='',port='')
    cur=conn.cursor()
    query="""insert into candidates(name,email,mobile,education,skill) values
                (%s,%s,%s,%s,%s)
                on conflict(email)
                do update set
                name=excluded.name,
                mobile=excluded.mobile,
                education=excluded.education,
                skill=excluded.skill;"""
    cur.execute(query,(d['name'],','.join(d['email']),','.join(d['mobile']),
                       ','.join(d['education']),','.join(d['skills'])))
    conn.commit()