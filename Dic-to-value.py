import mysql.connector
import re


"""How do you get key and value in hole string type dictionary."""


db = mysql.connector.connect()

mycursor = db.cursor()




# re.compile(r'[0-9]{3}:\s[0-9]{1}')



for i in mycursor.fetchall():
    pattern = re.compile(r'[0-9]{3}:\s[0-9]{1}')
    matches = pattern.findall(i[5])
    for match in matches:
        if int(match[0:3]) == 111:
            for i in [int(match[0:3]), int(match[5:7])]:
                print(i)


# HOW DO YOU APPEND PYTHON DICTIONARY IN MYSQL DATBASE IN A ONE COLUMN?

su = 111
n = 2

pc_pq = {su: n}

mycursor.execute(f"INSERT INTO customer(date_time, name, phone_no, item_count, pcode_pquantity, amount) VALUES(NOW(), 'Suman', 6204584349, 2, '{pc_pq}', 270)")




db.commit()
db.close()

#
# How do you get specific values from dictionary who is enter in mysql database

db = mysql.connector.connect(host='localhost', user='root', passwd='1234', database='customers')
mycursor = db.cursor()

mycursor.execute(f"SELECT * FROM customer WHERE name='Suman Kumar'  AND phone_no=6204284349")


for key, values in eval(mycursor.fetchall()[0][5]).items():
    if key == 555:
        print(values)

db.commit()
db.close()