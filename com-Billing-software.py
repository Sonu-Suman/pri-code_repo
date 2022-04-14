import random
import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import datetime
import mysql.connector
import string
from random import *
from tkinter import scrolledtext
import sys
import random









print("   _____________________  __           __   _               _                           _           __")
print("  //--------------------  ||           ||  | \\             / |           __            | \\          ||")
print(" //                       ||           ||  ||\\\\           //||          //\\\\           ||\\\\         ||")
print("//                        ||           ||  || \\\\         // ||         //  \\\\          || \\\\        ||")
print("\\\\                        ||           ||  ||  \\\\       //  ||        //    \\\\         ||  \\\\       ||")
print(" \\\\                       ||           ||  ||   \\\\     //   ||       //      \\\\        ||   \\\\      ||")
print("  \\\\__________________    ||           ||  ||    \\\\   //    ||      //        \\\\       ||    \\\\     ||")
print("   \\\\----------------\\\\   ||           ||  ||     \\\\_//     ||     //__________\\\\      ||     \\\\    ||")
print("                      \\\\  ||           ||  ||               ||    //------------\\\\     ||      \\\\   ||")
print("                       \\\\ ||           ||  ||               ||   //              \\\\    ||       \\\\  ||")
print("                       // \\\\           //  ||               ||  //                \\\\   ||        \\\\ ||")
print("                      //   \\\\         //   ||               || //                  \\\\  ||         \\\\||")
print(" ____________________//     \\\\_______//    ||               ||//                    \\\\ ||          \\_|")
print(" --------------------/       \\-------/                                                                    ")










# =========================DATE AND TIME===============================================================================
now = datetime.datetime.now()
odate = now.strftime("%H:%M:%S")


dt = datetime.date.today()

# ================================FOR BILL NUMBER=====================================================================
ch = string.ascii_letters + string.digits

bill_no = "".join(choice(ch) for x in range(randint(24, 25)))



# ========================================FOR DATABASE=================================================================
mydb = mysql.connector.connect(host='localhost', user='root', passwd='1234', database='customers')
mycursor = mydb.cursor()


# ===================================DATABASE CALL======================================================================

def database_call():
    mycursor.execute(f"SELECT * FROM stock WHERE p_id={p_code_e1.get()}")
    for i in mycursor.fetchall():
        return i


def for_result_database_call(id):
    mycursor.execute(f"SELECT * FROM stock WHERE p_id={id}")
    for i in mycursor.fetchall():
        return i


# ==============================================================REMOVE FROM BILL========================================
def remove_from_bill():
    mycursor.execute(f"SELECT * FROM customer WHERE name='{c_name_e1.get()}'  AND phone_no={c_phone_e2.get()}")

    sd = mycursor.fetchall()
    sp = eval(sd[0][5])

    li = []
    for key, values in sp.items():
        li.append(key)

    if int(p_code_e1.get()) in li:
        mycursor.execute(f"SELECT * FROM customer WHERE name='{c_name_e1.get()}'  AND phone_no={c_phone_e2.get()}")
        sd1 = mycursor.fetchall()[-1]
        # sp1 = eval(sd1[0][5])
        sp1 = eval(sd1[5])
        for key1, values1 in sp1.items():
            if key1 == int(p_code_e1.get()):
                value = values1 - int(p_quantity_e3.get())
                sp1[int(p_code_e1.get())] = value

                mycursor.execute(f'SELECT * FROM stock WHERE p_id={key1}')

                am = mycursor.fetchall()

                # total_amount = int(sd1[0][6]) - (int(am[0][3]) * int(p_quantity_e3.get()))
                total_amount = int(sd1[6]) - (int(am[0][3]) * int(p_quantity_e3.get()))

                mycursor.execute(f"UPDATE customer SET pcode_pquantity='{sp1}', amount={total_amount}  WHERE Id={sd1[0]}")

                mydb.commit()
    else:
        messagebox.showerror("NOT IN SHOPPING LIST", 'YOU HAD NOT PURCHASED THIS ITEM!')

    p_quantity_e3.delete(0, tk.END)
    p_name_e2.delete(0, tk.END)
    p_code_e1.delete(0, tk.END)


# =========================================================BILL GENERATING==============================================
def bill_generate():
    billing_window.config(state=NORMAL)
    mycursor.execute(f"SELECT * FROM customer WHERE name='{c_name_e1.get()}'  AND phone_no={c_phone_e2.get()}")

    st = mycursor.fetchall()

    billing_window.delete('10.0', tk.END)

    for key, values in eval(st[-1][5]).items():
        pro_price0 = for_result_database_call(key)
        pro_amount0 = int(pro_price0[3]) * int(values)

        quantity_update = int(pro_price0[2]) - int(values)
        mycursor.execute(f"UPDATE stock SET p_quantity={quantity_update} WHERE p_id={key}")
        mydb.commit()

        billing_result0 = f"\n{pro_price0[1]}\t\t\t\t    {values}\t\t\t\t{pro_price0[3]}\t\t\t    {pro_amount0}"

        billing_window.insert(tk.END, billing_result0)


    billing_result = f"\n================================================================================================" \
                     f"\n\t\t\t\t\t\t\t\t\tBILLING AMOUNT = {st[-1][6]} ₹\n" \
                     f"++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++\n\t\t\t" \
                     f"Thank you for Shopping in Kanha Complex. Have a nice day!\n\t\t\t\tPlease Visit again!"
    billing_window.insert(tk.END, billing_result)
        # cur_inp = billing_window.get('1.0', 'end')
        # fl = open("bill.txt", "w+")
        # fl.write(cur_inp)
        # fl.close()

    billing_window.config(state=DISABLED)


# ==================================================NEXT ENTRY FOR PRODUCT==============================================
def next_entry():

    billing_window.config(state=NORMAL)
    l = []
    mycursor.execute("SELECT p_id FROM stock")
    for i in mycursor.fetchall():
        l.append(int(i[0]))

    if int(p_code_e1.get()) in l:
        pro_price1 = database_call()
        pro_amount = int(pro_price1[3]) * int(p_quantity_e3.get())


        mycursor.execute(f"SELECT * FROM customer WHERE name='{c_name_e1.get()}'  AND phone_no={c_phone_e2.get()}")

        for i in (mycursor.fetchall())[-1]:
            id = i[0]

            t = (int(i[4]) + 1)

            s = eval(i[5])

            s[int(p_code_e1.get())] = int(p_quantity_e3.get())

            total_amount = int(i[6]) + pro_amount

            mycursor.execute(
                f"UPDATE customer SET item_count={t}, pcode_pquantity='{s}', amount={total_amount} WHERE Id={id}")

            mydb.commit()

        if int(pro_price1[2]) >= int(p_quantity_e3.get()):

            result_row = f"\n{pro_price1[1]}\t\t\t\t    {p_quantity_e3.get()}\t\t\t\t{pro_price1[3]}\t\t\t    {pro_amount}"

            billing_window.insert(tk.END, result_row)
        else:
            messagebox.showinfo('QUANTITY EXCESS', 'Your product quantity is high from our store!')
    else:
        messagebox.showerror("PRODUCT CODE ERROR", "Please select right product code!")

    billing_window.config(state=DISABLED)

    p_quantity_e3.delete(0, tk.END)
    p_name_e2.delete(0, tk.END)
    p_code_e1.delete(0, tk.END)



# -----------------------------ADD PRODUCT IN BILL WINDOW-----------------------------------------------------
def add_product():
    billing_window.config(state=NORMAL)

    billing_window.delete("1.0", "end")
    if (c_name_e1.get() != '') or (c_phone_e2.get() != ''):
        if (c_phone_e2.get()).isdigit():
            if len(c_phone_e2.get()) == 10:

                l = []
                mycursor.execute("SELECT p_id FROM stock")
                for i in mycursor.fetchall():
                    l.append(int(i[0]))

                if int(p_code_e1.get()) in l:
                    try:
                        pro_price2 = database_call()
                        pro_amount = int(pro_price2[3]) * int(p_quantity_e3.get())

                        p1 = int(p_code_e1.get())
                        p3 = int(p_quantity_e3.get())

                        pc_pq = {p1: p3}

                        item = 1
                        mycursor.execute(f"INSERT INTO customer(date_time, name, phone_no, item_count, pcode_pquantity, amount) VALUES(NOW(), '{c_name_e1.get()}', {c_phone_e2.get()}, {item}, '{pc_pq}', {pro_amount})")

                        mydb.commit()

                        """
                        mycursor.execute(f"SELECT * FROM customer WHERE name={c_name_e1.get()} AND phone_no={c_phone_e2.get()}")
                        
                        for i in mycursor.fetchall():
                            s2 = i[0]
                            
                        for_calling_customer_database(s2)"""

                        if int(pro_price2[2]) >= int(p_quantity_e3.get()):
                            result_bill = (f"\t\t\t\tWELCOME IN KANHA COMPLEX\nDate :  {dt}\t\t\t\t\t\t\t\t\t\t   Time : {odate}\nBill Number : {bill_no}" \
                                   f"\nCustomer name :  {c_name_e1.get()}\nCustomer Phone Number :  {c_phone_e2.get()}" \
                                   f"\n================================================================================================" \
                                   f"\nPRODUCT\t\t\t\tQUANTITY\t\t\t\tPRODUCT\t\t\tAMOUNT" \
                                   f"\nNAME\t\t\t\t\t\t\t\tPRICE(in ₹)\t\t\t  (in ₹)\n----------------------------------------------------------------------------------------------------------------------------------------------------------------------------" \
                                   f"\n{pro_price2[1]}\t\t\t\t    {p_quantity_e3.get()}\t\t\t\t{pro_price2[3]}\t\t\t    {pro_amount}")

                            billing_window.insert(tk.END, result_bill)
                        else:
                            messagebox.showinfo('QUANTITY EXCESS', 'Your product quantity is high from our store!')
                    except:
                        messagebox.showerror("ERROR",
                             "Please You first type in product details section then you press ADD PRODUCT button!")
                else:
                    messagebox.showerror("PRODUCT CODE ERROR", "Please select right product code!")
            else:
                messagebox.showerror("PHONE NO.", 'Please enter 10 digit mobile phone number!')
        else:
            messagebox.showerror("PHONE No.", "Please enter right mobile phone number.")
    else:
        messagebox.showerror("IDENTIFICATION ERROR", 'Please You first enter your personal credential!')


    billing_window.config(state=DISABLED)

    p_quantity_e3.delete(0, tk.END)
    p_name_e2.delete(0, tk.END)
    p_code_e1.delete(0, tk.END)





# tkinter initialize
root = tk.Tk()
root.minsize(1440, 755)
root.title("Billing System")

customer_name = StringVar()
customer_phone_no = StringVar()
product_code = StringVar()
product_name = StringVar()
product_quantity = StringVar()

# title
title = Label(root, text='Billing Software', bd=10, bg='cadet blue', fg='white', relief=GROOVE,
              font=('Times New Roman', 32, 'bold'), pady=2)
title.pack(fill=X)


def disable_button():
    new_entry1.configure(state=DISABLED)

    update_stock1.configure(state=DISABLED)

    update_price1.configure(state=DISABLED)

    delete_stock1.configure(state=DISABLED)

    add_to_bill1.configure(state=DISABLED)

    rm_from_bill1.configure(state=DISABLED)

    next_entry1.configure(state=DISABLED)

    generate_bill1.configure(state=DISABLED)

    clear1.configure(state=DISABLED)

    c_phone_e2.config(state=DISABLED)

    c_name_e1.config(state=DISABLED)

    p_code_e1.config(state=DISABLED)

    p_name_e2.config(state=DISABLED)

    p_quantity_e3.config(state=DISABLED)

    p_exit1.config(state=DISABLED)


def able_button():
    new_entry1.configure(state=NORMAL)

    update_stock1.configure(state=NORMAL)

    update_price1.configure(state=NORMAL)

    delete_stock1.configure(state=NORMAL)

    add_to_bill1.configure(state=NORMAL)

    rm_from_bill1.configure(state=NORMAL)

    next_entry1.configure(state=NORMAL)

    generate_bill1.configure(state=NORMAL)

    clear1.configure(state=NORMAL)

    c_phone_e2.config(state=NORMAL)

    c_name_e1.config(state=NORMAL)

    p_code_e1.config(state=NORMAL)

    p_name_e2.config(state=NORMAL)

    p_quantity_e3.config(state=NORMAL)

    p_exit1.config(state=NORMAL)


# ++++++++++++++++++++++++++++++++++++++FOR CLEAR+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
def clear():
    billing_window.delete("1.0", "end")
    p_code_e1.delete(0, tk.END)
    c_name_e1.delete(0, tk.END)
    c_phone_e2.delete(0, tk.END)
    p_name_e2.delete(0, tk.END)
    p_quantity_e3.delete(0, tk.END)
    billing_window.config(state=NORMAL)
    billing_window.delete("1.0", "end")
    billing_window.config(state=DISABLED)


# ===========================================DELETE STOCK==============================================================

def open_delete_stock():
    fr5 = Frame(root, bg='cadet blue')
    fr5.pack()

    disable_button()

    def delete_stock():
        p5 = p_code5_e1.get()

        def next():
            try:
                mycursor.execute(f"SELECT * FROM stock WHERE p_id='{p5}'")
                for row in mycursor.fetchall():
                    if row[0] == p5:
                        mycursor.execute(f"DELETE FROM stock WHERE p_id='{p5}'")
                        co = messagebox.askyesno('DElETE STOCK', f'You product_id={p5} wanna be delete!')
                        if co > 0:
                            mydb.commit()
                        else:
                            mydb.rollback()
            except:
                messagebox.showerror('PRODUCT NOT REGISTERED', f'Product_id={p5} has not registered!')

            p_code5_e1.delete(0, tk.END)
            fr5.pack_forget()

        next()

        able_button()

    def fr5_exit():
        fr5.destroy()
        able_button()

    fr5_label = Label(fr5, text="DELETE STOCK", font=('arial', 18, 'bold'), fg='#ffd700', bg='cadet blue')
    fr5_label.grid(row=0, column=0, padx=20, pady=5)

    p_code5_label = Label(fr5, text="Product Code:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
    p_code5_label.grid(row=1, column=0, padx=20, pady=5)

    p_code5_e1 = Entry(fr5, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue', textvariable=StringVar())
    p_code5_e1.grid(row=1, column=1, padx=20, pady=5)

    # =================BUTTON FOR DELETE DATA======================================================================

    frame5_Btn_Entry1 = tk.Button(fr5, text='DELETE', bg='cadet blue', fg='white', font=('arial', 14, 'bold'), padx=15,
                                  command=delete_stock)

    frame5_Btn_Entry1.grid(row=1, column=2, sticky=N + E + W + S, padx=7, pady=10)

    frame5_Btn_Exit1 = tk.Button(fr5, text='EXIT', bg='cadet blue', fg='red', font=('arial', 14, 'bold'), padx=15,
                                 command=fr5_exit)

    frame5_Btn_Exit1.grid(row=2, column=2, sticky=N + E + W + S, padx=7, pady=10)


# +++++++++++++++++++++++++++++++++++++++++++++++UPDATE PRODUCT PRICE===================================================
def update_price():
    fr4 = Frame(root, bg='cadet blue')
    fr4.pack()

    disable_button()

    def entery3():

        mycursor.execute(f"SELECT * FROM stock WHERE p_id='{p_code4_e1.get()}'")

        def next2():
            for row in mycursor.fetchall():
                if row[0] == p_code4_e1.get():
                    mycursor.execute(f"UPDATE stock SET p_price='{p_price4_e2.get()}' WHERE p_id='{p_code4_e1.get()}'")
                    co = messagebox.askyesno('UPDATE PRICE',
                                             f'You price of product_id={p_code4_e1.get()} wan to be update.')
                    if co > 0:
                        mydb.commit()
                    else:
                        mydb.rollback()

            p_code4_e1.delete(0, tk.END)
            p_price4_e2.delete(0, tk.END)
            fr4.pack_forget()

        next2()

        able_button()

    def fr4_exit():
        fr4.destroy()
        able_button()

    fr4_label = Label(fr4, text="UPDATE PRICE", font=('arial', 18, 'bold'), fg='#ffd700', bg='cadet blue')
    fr4_label.grid(row=0, column=0, padx=20, pady=5)

    p_code4_label = Label(fr4, text="Product Code:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
    p_code4_label.grid(row=1, column=0, padx=20, pady=5)

    p_code4_e1 = Entry(fr4, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue')
    p_code4_e1.grid(row=1, column=1, padx=20, pady=5)

    p_price4_label = Label(fr4, text="Product Price:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
    p_price4_label.grid(row=2, column=0, padx=20, pady=5)

    p_price4_e2 = Entry(fr4, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue')
    p_price4_e2.grid(row=2, column=1, padx=20, pady=5)

    # =================BUTTON FOR UPDATING NEW DATA============================================================

    frame4_Btn_Entry1 = tk.Button(fr4, text='UPDATE PRICE', bg='cadet blue', fg='white', font=('arial', 14, 'bold'),
                                  padx=15, command=entery3)

    frame4_Btn_Entry1.grid(row=2, column=3, sticky=N + E + W + S, padx=27, pady=10)

    frame4_Btn_Exit1 = tk.Button(fr4, text='EXIT', bg='cadet blue', fg='red', font=('arial', 14, 'bold'),
                                 padx=15, command=fr4_exit)

    frame4_Btn_Exit1.grid(row=3, column=3, sticky=N + E + W + S, padx=27, pady=10)


# ---------------------------------------------------------------------------------------------------------------------


# ===============================================UPDATING STOCK QUANTITY================================================
def update_stock():
    fr3 = Frame(root, bg='cadet blue')
    fr3.pack()

    disable_button()

    def entery2():

        mycursor.execute(f"SELECT * FROM stock WHERE p_id='{p_code3_e1.get()}'")

        def next3():
            for row in mycursor.fetchall():
                if row[0] == p_code3_e1.get():
                    add_in_stock = int(row[2]) + int(p_quantity3_e2.get())
                    mycursor.execute(
                        f"UPDATE stock SET p_quantity={add_in_stock} WHERE p_id='{p_code3_e1.get()}'")
                    co = messagebox.askyesno('UPDATE PRICE',
                                             f'You quantity of product_id={p_code3_e1.get()} wan to be update.')
                    if co > 0:
                        mydb.commit()
                    else:
                        mydb.rollback()

            p_code3_e1.delete(0, tk.END)
            p_quantity3_e2.delete(0, tk.END)
            fr3.pack_forget()

        next3()

        able_button()

    def fr3_exit():
        fr3.destroy()
        able_button()

    fr3_label = Label(fr3, text="UPDATE STOCK", font=('arial', 18, 'bold'), fg='#ffd700', bg='cadet blue')
    fr3_label.grid(row=0, column=0, padx=20, pady=5)

    p_code3_label = Label(fr3, text="Product Code:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
    p_code3_label.grid(row=1, column=0, padx=20, pady=5)

    p_code3_e1 = Entry(fr3, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue')
    p_code3_e1.grid(row=1, column=1, padx=20, pady=5)

    p_quantity3_label = Label(fr3, text="Product Quantity:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
    p_quantity3_label.grid(row=2, column=0, padx=20, pady=5)

    p_quantity3_e2 = Entry(fr3, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue')
    p_quantity3_e2.grid(row=2, column=1, padx=20, pady=5)

    # =================BUTTON FOR UPDATING NEW DATA============================================================

    frame3_Btn_Entry1 = tk.Button(fr3, text='UPDATE STOCK', bg='cadet blue', fg='white', font=('arial', 14, 'bold'),
                                  padx=15, command=entery2)

    frame3_Btn_Entry1.grid(row=2, column=3, sticky=N + E + W + S, padx=27, pady=10)

    frame3_Btn_Exit1 = tk.Button(fr3, text='EXIT', bg='cadet blue', fg='red', font=('arial', 14, 'bold'),
                                 padx=15, command=fr3_exit)

    frame3_Btn_Exit1.grid(row=3, column=3, sticky=N + E + W + S, padx=27, pady=10)


# ---------------------------------------------------------------------------------------------------------------------

# ==================IF YOU DON'T KNOW PRODUCT CODE THEN YOU SEARCH HERE================================================
def search_item():

    f9 = Toplevel(root, bg='cadet blue')
    f9.title('Search product from product list')
    f9.geometry('500x340')

    def search():
        mycursor.execute(f"SELECT * FROM stock WHERE p_name='{search_box.get()}'")
        for i in mycursor.fetchall():
            command_label.config(text='Product Code: ')
            result_label.config(text=f"{i[0]}")

    f9_label = LabelFrame(f9, text="ENTER YOUR ITEM NAME HERE-", font=('TIMES NEW ROMAN', 20, 'bold'), fg='gold', bg='cadet blue')
    f9_label.place(x=0, y=10, relwidth=1, height=340)

    search_box = Entry(f9_label, font=('arial', 20, 'bold'), bd=2, fg='black', bg='cadet blue', width=24)
    search_box.grid(row=0, column=0, padx=15, pady=20)

    search_bttn = Button(f9_label, text='SEARCH', font=('arial', 12, 'bold'), fg='blue', bg='cadet blue', command=search)
    search_bttn.grid(row=1, column=1, padx=5, pady=10)

    exit_bttn = Button(f9_label, text='EXIT', font=('arial', 12, 'bold'), fg='red', bg='cadet blue', command=f9.destroy)
    exit_bttn.grid(row=1, column=0, sticky=W)

    command_label = Label(f9_label, text='', font=('arial', 20, 'bold'), fg='white', bg='cadet blue')
    command_label.grid(row=2, column=0, sticky=W)

    result_label = Label(f9_label, text='', font=('arial', 20, 'bold'), fg='gold', bg='cadet blue')
    result_label.grid(row=2, column=1)

# ----------------------------------------------------------------------------------------------------------------------


# ============================================For new product data enter================================================
def new_product_entry():
    fr2 = Frame(root, bg='cadet blue')
    fr2.pack()

    disable_button()

    def entry1():
        # pro_id = ''.join(list(random.choice(string.ascii_letters) for i in range(2))) + str(random.randint(1000, 9999))
        pro_id = random.randint(10000, 99999)

        def next2():

            try:
                mycursor.execute(
                    f"INSERT INTO stock(p_id, p_name, p_quantity, p_price) VALUES({pro_id}, '{(p_name2_e2.get()).upper()}', {p_quantity2_e3.get()}, {p_price2_e4.get()})")
                co = messagebox.askyesno('UPDATE PRODUCT LIST',
                                         f'You want to be this product add in product list with product_id={pro_id}.')
                if co > 0:
                    mydb.commit()
                    selection = tk.Label(text=("Your product id " + str(pro_id)), bg='black', fg='red')
                    selection.config(font=('cursive', 16, 'bold'))
                    selection.pack()
                    selection.after(4000, selection.destroy)
                else:
                    mydb.rollback()
            except:
                messagebox.showerror('PRODUCT CODE REGISTERED', f'This product={(p_name2_e2.get()).upper()} is already registered!')
                new_product_entry()

        next2()

        fr2.pack_forget()
        # p_code2_e1.delete(0, tk.END)
        p_name2_e2.delete(0, tk.END)
        p_quantity2_e3.delete(0, tk.END)
        p_price2_e4.delete(0, tk.END)

        able_button()

    def fr2_exit():
        fr2.destroy()
        able_button()

    fr2_label = Label(fr2, text="NEW PRODUCT REGISTRATION", font=('arial', 18, 'bold'), fg='#ffd700', bg='cadet blue')
    fr2_label.grid(row=0, column=0, padx=20, pady=5)

    p_code2_label = Label(fr2, text="Product Code:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
    p_code2_label.grid(row=1, column=0, padx=20, pady=5)

    p_code2_e1 = Label(fr2, text='Your product id generated after your submitting \nproduct details, Thank you!', font=('arial', 14, 'bold'), bd=2, fg='gold', bg='cadet blue')
    p_code2_e1.grid(row=1, column=1, padx=20, pady=5)

    p_name2_label = Label(fr2, text="Product Name:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
    p_name2_label.grid(row=2, column=0, padx=20, pady=5)

    p_name2_e2 = Entry(fr2, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue')
    p_name2_e2.grid(row=2, column=1, padx=20, pady=5)

    p_quantity2_label = Label(fr2, text="Product Quantity:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
    p_quantity2_label.grid(row=3, column=0, padx=20, pady=5)

    p_quantity2_e3 = Entry(fr2, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue')
    p_quantity2_e3.grid(row=3, column=1, padx=20, pady=5)

    p_price2_label = Label(fr2, text="Product Price:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
    p_price2_label.grid(row=4, column=0, padx=20, pady=5)

    p_price2_e4 = Entry(fr2, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue')
    p_price2_e4.grid(row=4, column=1, padx=20, pady=5)

    # =================BUTTON FOR CREATING NEW DATA============================================================

    frame2_Btn_Entry1 = tk.Button(fr2, text='REGiSTER', bg='cadet blue', fg='white', font=('arial', 14, 'bold'),
                                  padx=15, command=entry1)

    frame2_Btn_Entry1.grid(row=4, column=3, sticky=N + E + W + S, padx=27, pady=10)

    frame2_Btn_Exit1 = tk.Button(fr2, text='EXIT', bg='cadet blue', fg='red', font=('arial', 14, 'bold'), padx=15,
                                 command=fr2_exit)

    frame2_Btn_Exit1.grid(row=5, column=3, sticky=N + E + W + S, padx=27, pady=10)


# ---------------------------------------------------------------------------------------------------------------------


# ==================================FRAME1 - FRAME5===================================================================
# ======================================FRAME1==========================================================================
f1 = LabelFrame(root, text="Customers Details-", font=('arial', 12, 'bold'), fg='#ffd700', bg='cadet blue')
f1.place(x=2, y=76, relwidth=1)

c_name_label = Label(f1, text="Customer Name:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
c_name_label.grid(row=0, column=0, padx=20, pady=5)

c_name_e1 = Entry(f1, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue', textvariable=customer_name)
c_name_e1.grid(row=0, column=1, padx=20, pady=5)

c_phone_label = Label(f1, text="Customer Phone no:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
c_phone_label.grid(row=0, column=2, padx=20, pady=5)

c_phone_e2 = Entry(f1, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue', textvariable=customer_phone_no)
c_phone_e2.grid(row=0, column=3, padx=20, pady=5)

# ======================================PRODUCT DETAILS SECTION=========================================================

f2 = LabelFrame(root, text="Product Details-", font=('arial', 12, 'bold'), fg='#ffd700', bg='cadet blue')
f2.place(x=2, y=150, relwidth=1)

p_code_label = Label(f2, text="Product Code:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
p_code_label.grid(row=0, column=0, padx=20, pady=5)

p_code_e1 = Entry(f2, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue', textvariable=product_code)
p_code_e1.grid(row=0, column=1, padx=20, pady=5)

p_name_label = Label(f2, text="Product Name:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
p_name_label.grid(row=1, column=0, padx=20, pady=5)

p_name_e2 = Entry(f2, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue', textvariable=product_name)
p_name_e2.grid(row=1, column=1, padx=20, pady=5)

p_quantity_label = Label(f2, text="Product Quantity:", font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
p_quantity_label.grid(row=2, column=0, padx=20, pady=5)

p_quantity_e3 = Entry(f2, font=('arial', 14, 'bold'), bd=2, fg='black', bg='cadet blue', textvariable=product_quantity)
p_quantity_e3.grid(row=2, column=1, padx=20, pady=5)

p_exit1 = Button(f2, text='EXIT', bg='cadet blue', fg='red', font=('arial', 14, 'bold'), padx=5, pady=0,
                 command=root.quit)
p_exit1.grid(row=7, column=1, sticky=E + S)

p_code_list = Button(f2, text="Product Code List", font=('arial', 14, 'bold'), fg='black', bg='cadet blue', command=search_item)
p_code_list.grid(row=7, column=0, sticky=S+W)

# ----------------------------------------GENERATING BILL WINDOW-----------------------------------------------------
billing_window = scrolledtext.ScrolledText(f2, font=('arial', 12, 'bold'), wrap=tk.WORD, bd=2, fg='black', bg='white',
                                           height=23, width=96, state=DISABLED)
billing_window.grid(row=1, rowspan=7, column=2, columnspan=3)

title2 = Label(f2, text='Bill', bd=5, bg='light gray', fg='black', width=35, relief=GROOVE,
               font=('Times New Roman', 31, 'bold'))
title2.grid(row=0, column=2, columnspan=3)

# ---------------------------------------------STOCK DETAILS BUTTON BAR------------------------------------------------
f3 = LabelFrame(root, text="Stock Details-", font=('arial', 12, 'bold'), fg='#ffd700', bg='cadet blue', bd=5)
f3.place(x=2, y=680, relwidth=1, height=120)

p_quantity1_label = Label(f3, fg='white', bg='cadet blue')
p_quantity1_label.grid(row=0, column=0)

f5 = LabelFrame(root, font=('arial', 12, 'bold'), fg='#ffd700', bg='white', bd=2)
f5.place(x=2, y=700, relwidth=1)

# =====================================BUTTONS==========================================================================

new_entry1 = Button(f5, text='New Stock Entry', bg='cadet blue', fg='white', font=('arial', 10, 'bold'), padx=10,
                    pady=10, command=new_product_entry)
new_entry1.grid(row=0, column=0, padx=10)

update_stock1 = Button(f5, text='Update Stock', bg='cadet blue', fg='white', font=('arial', 10, 'bold'), padx=10,
                       pady=10, command=update_stock)
update_stock1.grid(row=0, column=1, padx=10)

update_price1 = Button(f5, text='Update Price', bg='cadet blue', fg='white', font=('arial', 10, 'bold'), padx=10,
                       pady=10, command=update_price)
update_price1.grid(row=0, column=2, padx=10)

delete_stock1 = Button(f5, text='Delete Stock', bg='cadet blue', fg='white', font=('arial', 10, 'bold'), padx=10,
                       pady=10, command=open_delete_stock)
delete_stock1.grid(row=0, column=3, padx=10)

add_to_bill1 = Button(f5, text='NEW BILL', bg='cadet blue', fg='white', font=('arial', 12, 'bold'), padx=10, pady=8,
                      command=add_product)
add_to_bill1.grid(row=0, column=4, padx=30)

rm_from_bill1 = Button(f5, text='REMOVE FROM BILL', bg='cadet blue', fg='white', font=('arial', 12, 'bold'), padx=10,
                       pady=8, command=remove_from_bill)
rm_from_bill1.grid(row=0, column=5, padx=20)

next_entry1 = Button(f5, text='NEXT  ITEM', bg='cadet blue', fg='white', font=('arial', 12, 'bold'), padx=10, pady=8,
                     command=next_entry)
next_entry1.grid(row=0, column=6, padx=20)

generate_bill1 = Button(f5, text='GENERATE BILL', bg='cadet blue', fg='white', font=('arial', 12, 'bold'), padx=10,
                        pady=8, command=bill_generate)
generate_bill1.grid(row=0, column=7, padx=20)

clear1 = Button(f5, text='CLEAR', bg='cadet blue', fg='white', font=('arial', 12, 'bold'), padx=10, pady=8,
                command=clear)
clear1.grid(row=0, column=8, padx=20)


# -----------------------------------------------------------------------------------------------------------------------

# Close Programme
root.mainloop()