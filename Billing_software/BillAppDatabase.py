import mysql.connector
from tkinter import messagebox
import tkinter as tk


# =============================================For DATABASE==================================================================================================
class Database:

    def __init__(self):
        self.mydb = mysql.connector.connect(host='localhost', user='root', passwd='1234', database='customers')
        self.mycursor = self.mydb.cursor()

    # ===================================DATABASE CALL======================================================================

    # ================================For Product Database=====================================================================
    def database_call(self, product_code):
        self.mycursor.execute(f"SELECT * FROM stock WHERE p_id={product_code}")
        return self.mycursor.fetchall()


    def product_id_from_db(self):
        self.mycursor.execute("SELECT p_id FROM stock")
        return self.mycursor.fetchall()


    def adding_information(self, product_id, new_product_name, new_product_quantity, new_product_price):
        self.mycursor.execute(
            f"INSERT INTO stock(p_id, p_name, p_quantity, p_price) VALUES({product_id}, '{new_product_name}', {new_product_quantity}, {new_product_price})")
        confirmation_from_administrator = messagebox.askyesno('UPDATE PRODUCT LIST',
                                                              f'You want to be this product add in product list with product_id={product_id}.')
        if confirmation_from_administrator > 0:
            self.mydb.commit()
            selection = tk.Label(text=("Your product id " + str(product_id)), bg='black', fg='red')
            selection.config(font=('cursive', 16, 'bold'))
            selection.pack()
            selection.after(4000, selection.destroy)
        else:
            self.mydb.rollback()


    def search_product_code(self, item_name):
        self.mycursor.execute(f"SELECT * FROM stock WHERE p_name='{item_name}'")
        return self.mycursor.fetchall()


    def check_product(self, product_code, adding_quantity):
        self.mycursor.execute(f"SELECT * FROM stock WHERE p_id={product_code}")

        for row in self.mycursor.fetchall():
            if row[0] == product_code:
                self.mydb.commit()
                add_in_stock = int(row[2]) + int(adding_quantity)
                self.mycursor.execute(f"UPDATE stock SET p_quantity={add_in_stock} WHERE p_id={product_code}")
                confirmation_msg = messagebox.askyesno('UPDATE Quantity',
                                                       f'Do You want to be update the quantity of product_id={product_code}.')
                if confirmation_msg > 0:
                    self.mydb.commit()
                else:
                    self.mydb.rollback()
    

    def updating_price_in_database(self, product_code, new_price):
        self.mycursor.execute(f"SELECT * FROM stock WHERE p_id='{product_code}'")

        for row in self.mycursor.fetchall():
            if row[0] == product_code:
                self.mycursor.execute(f"UPDATE stock SET p_price='{new_price}' WHERE p_id='{product_code}'")
                confirmation_msg = messagebox.askyesno('UPDATE PRICE',
                                                       f'You price of product_id={product_code} wan to be update.')
                if confirmation_msg > 0:
                    self.mydb.commit()
                else:
                    self.mydb.rollback()


    def deleting_product_command(self, product_code):
        self.mycursor.execute(f"SELECT * FROM stock WHERE p_id='{product_code}'")
        self.mycursor.execute(f"DELETE FROM stock WHERE p_id='{product_code}'")
        confirmation_msg = messagebox.askyesno('DElETE STOCK', f'You product_id={product_code} wanna be delete!')
        if confirmation_msg > 0:
            self.mydb.commit()
        else:
            self.mydb.rollback()


    def update_quantity(self, quantity_update, key):
        self.mycursor.execute(f"UPDATE stock SET p_quantity={quantity_update} WHERE p_id={key}")
        self.mydb.commit()



    # =====================================Customer Database call=======================================================
    def last_current_customer(self, customer_name, customer_phone_number):
        self.mycursor.execute(
            f"SELECT * FROM customer WHERE name='{customer_name}'  AND phone_no={customer_phone_number}")
        return self.mycursor.fetchall()


    def adding_customer_with_purchased_item(self, total_number_of_item_purchased_by_customer,
                                            items_and_no_of_items_purchased_by_customer, total_amount, customer_id):
        self.mycursor.execute(
            f"UPDATE customer SET item_count={total_number_of_item_purchased_by_customer}, pcode_pquantity='{items_and_no_of_items_purchased_by_customer}', amount={total_amount} WHERE Id={customer_id}")

        self.mydb.commit()


    def Updating_just_recent_customer_data(self, key1):
        self.mycursor.execute(f'SELECT * FROM stock WHERE p_id={key1}')
        return self.mycursor.fetchall()


    def totaly_update_customer_data(self, just_recent_item_purchased_by_customer, total_amount,
                                    more_specific_customer_data):
        self.mycursor.execute(
            f"UPDATE customer SET pcode_pquantity='{just_recent_item_purchased_by_customer}', amount={total_amount}  WHERE Id={more_specific_customer_data[0]}")

        self.mydb.commit()


    def adding_more_product_in_current_customer(self, customer_name, customer_phone_number, no_of_item,
                                                product_code_and_product_quantity, product_amount):
        self.mycursor.execute(
            f"INSERT INTO customer(date_time, name, phone_no, item_count, pcode_pquantity, amount) VALUES(NOW(), '{customer_name}', {customer_phone_number}, {no_of_item}, '{product_code_and_product_quantity}', {product_amount})")
        self.mydb.commit()
        

    def for_result_database_call(self, id):
        self.mycursor.execute(f"SELECT * FROM stock WHERE p_id={id}")
        for i in self.mycursor.fetchall():
            return i