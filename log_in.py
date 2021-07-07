# Import library
import sqlite3
import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk
import time



# THIS IS ALL ABOUT TKINTER AND TKINTER SCREEN--------------------------------------------------------------------------

root = Tk()
root.geometry('470x500')
root.title('Log In System')


# logo---------------------------------------------------------------

# first logo---------------------------

logo1 = Image.open('C:/Users/HP/PycharmProjects/pythonProject/image/clock.png')
logo1 = ImageTk.PhotoImage(logo1)
logo_label1 = tk.Label(image=logo1)
logo_label1.image = logo1

# Second logo------------------------

logo2 = Image.open('C:/Users/HP/PycharmProjects/pythonProject/logo+name.png')
logo2 = ImageTk.PhotoImage(logo2)
logo_label2 = tk.Label(image=logo2)
logo_label2.image = logo2


# For popup page

# functions ----------------------------------
def popup():
    global pop
    pop = Toplevel(root)
    pop.title('Login')
    pop.geometry('450x100')

    global me
    fr1 = Frame(pop)
    fr1.pack(pady=4)

    def enter():

        # THIS IS ALL ABOUT DATA DATASET--------------------------------------------------------------------------------
        t1 = time.time()

        conn = sqlite3.connect('C:/Users/HP/PycharmProjects/pythonProject/users.db')

        c = conn.cursor()

        c.execute("SELECT * FROM user")

        for row in c.fetchall():
            if row[0] == e1.get():
                if row[-1] == int(e2.get()):
                    print(row[0:])

                else:
                    print("Your password is wrong")
                    break

        # print("Your name is not in user database.\nSo our kindly request to you please first register your data. Thank You!")

        t2 = time.time()
        print(t2-t1)

        e1.delete(0, tk.END)
        e2.delete(0, tk.END)

    # ------------------------------------------------------------------------------------------

    lbl1 = Label(fr1, text='ID :', font=20)
    lbl1.grid(row=1, column=1, pady=7)
    e1 = Entry(fr1, width=15, font=25)
    e1.grid(row=1, column=2)

    lbl2 = Label(fr1, text='PASSWORD :', font=20)
    lbl2.grid(row=2, column=1)
    e2 = Entry(fr1, width=15, font=25)
    e2.grid(row=2, column=2)

    btn1 = Button(fr1, text='ENTER', width=10, font=('arial', 16, 'bold'), fg='green', bg='light green', command=enter)
    # btn1.config(font=('arial', 16, 'bold'))
    btn1.grid(row=1, column=3, rowspan=2, sticky=N + E + W + S, padx=7, pady=10)


# For page one----------------------------------------------------------------------------------------------------------

def button_():
    for i in [1]:

        popup()


bt1 = Button(root, text='NEXT', font=('arial', 16, 'bold'), fg='blue', bg='light grey', padx=20, pady=5,
             command=button_)
bt2 = Button(root, text='EXIT', font=('arial', 16, 'bold'), fg='red', bg='light grey', padx=20, pady=5,
             command=root.destroy)

# Packing and griding----------------------------------------------------------------------------

logo_label1.grid(row=0)
logo_label2.grid(row=1, column=0, columnspan=2)
bt1.grid(row=2, column=1)
bt2.grid(row=2, column=0)


# End of loop
root.mainloop()