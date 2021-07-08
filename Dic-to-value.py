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
