import sqlite3


conn = sqlite3.connect('users.db')

c = conn.cursor()

# Create a table in dataset
"""
c.execute("CREATE TABLE user (
                 first_name str,
                 last_name str,
                 gmail str,
                 password int
             )")
"""

"""
# Add data in dataset

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
gmail = input("Enter your gmail here: ")
password = int(input("Enter your password here: "))

c.execute(f"INSERT INTO user VALUES ('{first_name}', '{last_name}', '{gmail}', '{password}')")
"""

# Access the data from dataset

c.execute("SELECT * FROM user")


# If you dont exicute row id but if need then, you run this command instead of

"""
c.execute("SELECT rowid, * FROM user")
"""

"""
1). If your find first one data from dataset. Then

c.fetchone()

2). If you find specific number of rows in dataset, then 

c.fetchmany(3)

3). If you want be all access data from dataset, then

c.fetchall()




mycursor.execute("INSERT INTO customer(date_time, name, phone_no, item_count, pcode_pquantity, amount) VALUES(NOW(), 'Ankit Kumar', 6204584349, 2, '{111: 2, 333: 4}', 210)")






"""

# delete a row from dataset
# c.execute("DELETE FROM user WHERE first_name=Lalu")

for row in c.fetchall():
    if row[0] == 'suman':
        print(row[0:])


# Commit our command
conn.commit()

# Close the dataset
conn.close()