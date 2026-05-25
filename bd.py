import pymysql

def vhod(login,password):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='addd'
    )
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("select id,login, password,role From user WHERE login = %s and password = %s",(login,password))
    alvi = cursor.fetchone()
    conn.close()
    cursor.close()
    if alvi:
        return {'success': True, 'message':"успешно вошли", 'user_data': alvi}
    else:
        return {'success': False, 'message': "данные не верны"}

def kart(sort = ''):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='addd'
    )
    cursor = conn.cursor()
    sql = "select id,name,foto,price,skidka,data From infa" + sort

    cursor.execute(sql)
    alvi = cursor.fetchall()
    conn.close()
    cursor.close()
    return alvi
def summa(id_user):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='addd'
    )
    cursor = conn.cursor()


    cursor.execute("SELECT SUM(i.price) AS total_sum FROM zakaz z JOIN infa i ON z.id_infa = i.id WHERE z.id_user = %s",(id_user,))
    alvi = cursor.fetchone()
    conn.close()
    cursor.close()
    return alvi[0]
def dob_tov(name,foto,price,skidka):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='addd'
    )
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO infa(name,foto,price,skidka) VALUES (%s,%s,%s,%s)",(name,foto,price,skidka))
        conn.commit()
        return {'success':True, 'message': "успешно добавлено"}

    except Exception as e:
        return {'success': False, 'message': str(e)}

    finally:

        conn.close()
        cursor.close()

def imya(id):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='addd'
    )
    cursor = conn.cursor()


    cursor.execute("select name From user where id = %s",(id,))
    alvi = cursor.fetchone()
    conn.close()
    cursor.close()
    return alvi[0]
def imya2(id):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='addd'
    )
    cursor = conn.cursor()


    cursor.execute("select name From user where id = %s",(id,))
    print("ID:", id)
    alvi = cursor.fetchone()
    print("RESULT:", alvi)
    conn.close()
    cursor.close()
    return alvi[0]


def dob_zakaz(oplata,id_infa,id_user,adres,status = 'новый'):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='addd'
    )
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO zakaz(oplata,id_infa,id_user,date,adres,status) VALUES (%s,%s,%s,NOW(),%s,%s)",(oplata,id_infa,id_user,adres,status))
        conn.commit()
        return {'success':True, 'message': "успешно добавлено"}

    except Exception as e:
        return {'success': False, 'message': str(e)}

    finally:

        conn.close()
        cursor.close()

def redakt(name, foto, price, skidka,id):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='addd'
    )
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE infa SET name = COALESCE(NULLIF(%s, ''), name), foto = COALESCE(NULLIF(%s, ''), foto), price = COALESCE(NULLIF(%s, ''), price),skidka = COALESCE(NULLIF(%s, ''), skidka) WHERE id = %s",
                       (name, foto, price, skidka,id))
        conn.commit()
        return {'success': True, 'message': "успешно обновлено"}

    except Exception as e:
        return {'success': False, 'message': str(e)}

    finally:

        conn.close()
        cursor.close()


def zakaz(id_user, filtr=None):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='addd'
    )
    cursor = conn.cursor()

    sql = "SELECT z.oplata, i.name, i.foto, z.date, z.adres, z.status FROM zakaz z JOIN infa i ON i.id = z.id_infa WHERE z.id_user = %s"

    if filtr:
        sql += " AND z.status = %s"
        cursor.execute(sql, (id_user, filtr))
    else:
        cursor.execute(sql, (id_user,))

    result = cursor.fetchall()

    cursor.close()
    conn.close()
    return result

def obsh(id_user):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='addd'
    )
    cursor = conn.cursor()


    cursor.execute("SELECT i.price FROM zakaz z JOIN infa i ON i.id = z.id_infa WHERE id_user = %s",(id_user,))
    alvi = cursor.fetchone()
    conn.close()
    cursor.close()
    return alvi[0]

