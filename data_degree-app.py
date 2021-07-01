# import module
import tkinter as tk
from tkinter import *
import time
from tkinter import messagebox
from PIL import ImageTk, Image
import sqlite3

t_t1 = time.time()


def calculateangle(hour, minute):
    m_2 = minute // 5

    g = ((12 - hour) * 5) + minute
    l = [g, minute]
    m1 = max(l)
    angle = m1 * 6
    if angle > 180:
        angle = 360 - angle

    if (6 < hour) and (m_2 < 6):
        return str(angle) + '°\n\n⁕ This is the angle in ⫪. ⇒ \t\t\t\t\t%.4s' % str(angle / 180) + '⫪'
    elif (6 > hour) and (m_2 < 6):
        if angle < 0:
            angle = -1 * angle
        return str(angle) + '°\n\n⁕ This is the angle in ⫪. ⇒ \t\t\t\t\t%.4s' % str(angle / 180) + '⫪'
    elif (6 < hour) and (m_2 > 6):
        if angle < 0:
            angle = -1 * angle
        return str(angle) + '°\n\n⁕ This is the angle in ⫪. ⇒ \t\t\t\t\t%.4s' % str(angle / 180) + '⫪'
    elif (hour <= 6) and (m_2 >= 6):
        m0 = 60 - minute
        m1 = hour * 5
        m2 = m1 + m0
        angle = m2 * 6
        if angle > 180:
            angle = 360 - angle
        if angle < 0:
            angle = -1 * angle
        return str(angle) + '°\n\n⁕ This is the angle in ⫪.⇒ \t\t\t\t\t%.4s' % str(angle / 180) + '⫪'


t_t2 = time.time()


# This is GUI page our app-------------------------------33333333####################################3333333333333333
def msg1():
    if str(v.get()) == 'agree with our terms and conditions':
        if messagebox.askyesno('MESSAGE', 'Hi!, \nYou agree with our term and conditions..') > 0:
            def next2():
                frame1.grid_forget()

                # THIS IS NEW PAGE -------------------------------------------------------------------------------------
                frame2.grid()

                # THIS IS PREVIOUS PAGE --------------------------------------------------------------------------------
                # frame3.grid()

            next2()

        # HERE is there something


root = tk.Tk()
root.title("Degree Calculator")

root.maxsize(793, 762)

# Window frames--------------------------------------
frame1 = tk.Frame(root, bg="black")
frame2 = tk.Frame(root)
frame3 = tk.Frame(root, bg="#ffd700")
frame4 = tk.Frame(root, bg='cadet blue')
frame5 = tk.Frame(root, bg='cadet blue')
frame6 = tk.Frame(root, bg='cadet blue')
frame7 = tk.Frame(root, bg='cadet blue')
frame8 = tk.Frame(root, bg='cadet blue')

# =====================================FIRST FRAME=====================================================================

# Logo
logo1 = Image.open('C:/Users/HP/PycharmProjects/pythonProject/image/clock.png')
logo1 = ImageTk.PhotoImage(logo1)
logo_label1 = tk.Label(image=logo1)
logo_label1.image = logo1

# Rules and Regulation text='Enter your watch hour hand position:
T = tk.Text(frame1, height=25, width=70, fg='blue', bg='black', font=('Courier', 13))

rules = """Sri Radhe Radhe \n
           WELCOME!
           \n1). This is created by Suman kumar.\n\n2). This is beginning level of my problem solving project.
           \n3). You wait I see you my next level idea and innovation.\n\n4). This is fully secure for everyone for privacy.
           \n5). As we resume operations, considering the COVID-19 
  situation, different state governments have laid out their 
  respective protocols for passengers arriving at their 
  airports. Before you travel, make sure to read and 
  understand the complete guidelines of the city/state you 
  are travelling to and comply with the same so as to ease 
  your travel plans. Click here to download the customer 
  support guide for state-wise regulations updated as of 
  07th June, 2021. State-regulations are subject to change, 
  please also visit the state government website for further details.
           \n6). Thank you for using this and also for reading this."""

# Name of the logo and service
l = tk.Label(frame1, text="Angle made by the hour hand\nand the minute hand at any given time.")
l.config(font=("Courier", 20, "bold"), fg='red', bg="black")


# This is for Radiobutton

def sel():
    selection = tk.Label(text=("You are " + str(v.get())), bg='black', fg='white')
    selection.config(font=('cursive', 12, 'bold'))
    selection.grid(row=0, column=0)
    selection.after(1000, selection.destroy)


v = tk.StringVar(frame1, '0')

values = {"I accept terms and conditions": "agree with our terms and conditions",
          "I don't accept terms and conditions": "not agree with our terms and conditions"}

i = 0
for (text, value) in values.items():
    r = tk.Radiobutton(frame1, text=text, variable=v, value=value, command=sel)
    r.config(fg='green', font=('arial', 12, 'bold'), bg='black')
    r.grid(row=2 + i, column=1)
    i += 1


# Button

# Button for first page
btnNext = tk.Button(frame1, text="NEXT", padx=20, pady=5, bd=5, bg='black', fg='blue', command=msg1)
btnNext.config(font=('arial', 12, 'bold'))
btnExit1 = tk.Button(frame1, text="EXIT", padx=20, pady=5, bg='black', fg='red', command=root.quit)
btnExit1.config(font=('arial', 12, 'bold'))

# packing frame, widget and button.

# Logo
logo_label1.grid(row=0, column=0)

# Frame 1
frame1.grid()

# packing of Name of the logo and service
l.grid(pady=10, row=0, column=1)

# For rule and regulation
T.grid(row=1, column=1)

# Insert the rules
T.insert(tk.END, rules)

# Button

# button for first page
btnNext.grid(row=4, column=1)
btnExit1.grid(row=4, column=0)

# ===================================VALUE UPDATE FRAME ================================================================
# =======================================FRAME 4 =======================================================================


def update():
    def next5():
        # Exit from frame number2
        frame2.grid_forget()

        frame5.grid()

        # For database connection
        # ===========================START---------------------------
        conn = sqlite3.connect('C:/Users/HP/PycharmProjects/pythonProject/users.db')

        c = conn.cursor()

        c.execute("SELECT * FROM user WHERE first_name=(?)", (frame5_e1.get(),))

        # --------------------------------------FUNCTION END NOT CONNECTION-------------------------------
        for row in c.fetchall():
            if row[0] == frame5_e1.get():
                messagebox.showinfo(title="WELCOME!", message=f"Welcome Back {row[0]}!")

                def next6():
                    frame5.grid_forget()
                    frame6.grid()

                next6()


        # ===================DATABASE CONNECTION CLOSE============================
        conn.commit()
        conn.close()

    next5()


def back2():
    # Exit from frame number2
    frame5.grid_forget()
    frame6.grid_forget()
    frame7.grid_forget()
    frame8.grid_forget()

    frame5_e1.delete(0, tk.END)

    # Enter in frame number 3
    frame2.grid()


frame5_lbl0 = Label(frame5, text='FOR INFORMATION UPDATE!', font=20, bg='cadet blue', fg='red')
frame5_lbl0.grid(row=0, column=1, pady=15)

frame5_lbl1 = Label(frame5, text='First Name :', font=20, bg='cadet blue')
frame5_lbl1.grid(row=1, column=0, pady=15)
frame5_e1 = Entry(frame5, width=20, bd=3)
frame5_e1.config(font=('arial', 25, 'bold'))
frame5_e1.grid(row=1, column=1)

frame5_Btn_enter = tk.Button(frame5, text='ENTER', bg='cadet blue', fg='white', font=('arial', 14, 'bold'), command=update, padx=15)
frame5_Btn_enter.grid(row=1, column=2, sticky=N + E + W + S, padx=27, pady=10)

# =================================FRAME 6 FOR VALUE UPDATE===========================================================


def email_update():
    def next7():
        frame6.grid_forget()

        frame7.grid()

    next7()


def password_update():
    def next8():
        frame6.grid_forget()

        frame8.grid()

    next8()


frame6_lbl0 = Label(frame6, text='👉 FOR INFORMATION UPDATE!', font=20, bg='cadet blue', fg='#ffd700')
frame6_lbl0.grid(row=0, column=1, pady=15)

frame6_Btn_Gmail_Up = tk.Button(frame6, text='Email Update', bg='cadet blue', fg='green', font=('arial', 14, 'bold'),
                                command=email_update, padx=15, pady=15)

frame6_Btn_Password_Up = tk.Button(frame6, text='Password Update', bg='cadet blue', fg='red',
                                   font=('arial', 14, 'bold'), command=password_update)

frame6_Btn_back = tk.Button(frame6, text='Log In Page!', fg='blue', font=('arial', 14, 'bold'), pady=12, command=back2)
frame6_Btn_exit = tk.Button(frame6, text='Exit', fg='blue', font=('arial', 22, 'bold'), pady=2, command=root.quit)

frame6_Btn_Gmail_Up.grid(row=1, column=2, sticky=N + E + W + S, padx=27, pady=15)
frame6_Btn_Password_Up.grid(row=1, column=1, sticky=N + E + W + S, padx=27, pady=10)
frame6_Btn_back.grid(row=2, column=2, sticky=N + E + W + S, padx=20, pady=10)
frame6_Btn_exit.grid(row=2, column=1, sticky=N + E + W + S, padx=30, pady=10)

# =================================FRAME 6 END========================================================================

# ===============================================FRAME 7 START=========================================================


def enter7():
    # For database connection
    # ===========================START---------------------------
    conn = sqlite3.connect('C:/Users/HP/PycharmProjects/pythonProject/users.db')

    c = conn.cursor()

    # --------------------------------------FUNCTION END NOT CONNECTION-------------------------------
    if frame7_e1.get() == frame5_e1.get():
        c.execute(f"UPDATE user SET gmail = '{frame7_e2.get()}' WHERE first_name = '{frame5_e1.get()}'")

        # ===================DATABASE CONNECTION CLOSE============================
        conn.commit()
        print(f'UPDATED INFORMATION: \n({frame8_e1.get()}, {frame8_e2.get()})')

        messagebox.showinfo('Successful', 'Updated Successfully!')
    else:
        messagebox.showerror('Error', f'Please Enter same name!\n\t{(frame8_e1.get()).upper()}!')

    conn.close()

    frame7_e1.delete(0, tk.END)
    frame7_e2.delete(0, tk.END)


frame7_lbl1 = Label(frame7, text='FIRST NAME :', font=20, bg='cadet blue')
frame7_lbl1.grid(row=0, column=0, pady=15)
frame7_e1 = Entry(frame7, width=24, bd=3)
frame7_e1.config(font=('arial', 25, 'bold'))
frame7_e1.grid(row=0, column=2)

frame7_lbl2 = Label(frame7, text='NEW EMAIL :', font=20, bg='cadet blue')
frame7_lbl2.grid(row=1, column=0, padx=10)
frame7_e2 = Entry(frame7, width=24, bd=3)
frame7_e2.config(font=('arial', 24, 'bold'))
frame7_e2.grid(row=1, column=2, pady=15)

frame7_Btn_Entry1 = tk.Button(frame7, text='UPDATE', bg='cadet blue', fg='white', font=('arial', 14, 'bold'),
                              command=enter7,padx=15)

frame7_Btn_Back1 = tk.Button(frame7, text='LOG IN Page!', bg='cadet blue', fg='black', font=('arial', 14, 'bold'),
                             command=back2, padx=15)

frame7_Btn_Entry1.grid(row=0, column=3, sticky=N + E + W + S, padx=27, pady=10)
frame7_Btn_Back1.grid(row=1, column=3, sticky=N + E + W + S, padx=27, pady=10)

# ==================================================END FRAME 7=========================================================

# ===============================================FRAME 8 START=========================================================


def enter8():
    # For database connection
    # ===========================START---------------------------
    conn = sqlite3.connect('C:/Users/HP/PycharmProjects/pythonProject/users.db')

    c = conn.cursor()

    # --------------------------------------FUNCTION END NOT CONNECTION-------------------------------
    if frame8_e1.get() == frame5_e1.get():
        c.execute(f"UPDATE user SET password = {frame8_e2.get()} WHERE first_name = '{frame5_e1.get()}'")

        # ===================DATABASE CONNECTION CLOSE============================
        conn.commit()
        print(f'UPDATED INFORMATION: \n({frame8_e1.get()}, {frame8_e2.get()})')

        messagebox.showinfo('Successful', 'Updated Successfully!')
    else:
        messagebox.showerror('Error', f'Please Enter same name!\n\t{(frame8_e1.get()).upper()}!')


    conn.close()

    frame8_e1.delete(0, tk.END)
    frame8_e2.delete(0, tk.END)


frame8_lbl1 = Label(frame8, text='First Name :', font=20, bg='cadet blue')
frame8_lbl1.grid(row=0, column=0, pady=15)
frame8_e1 = Entry(frame8, width=20, bd=3)
frame8_e1.config(font=('arial', 25, 'bold'))
frame8_e1.grid(row=0, column=2)

frame8_lbl2 = Label(frame8, text='NEW PASSWORD :', font=20, bg='cadet blue')
frame8_lbl2.grid(row=1, column=0, padx=10)
frame8_e2 = Entry(frame8, width=20, bd=3)
frame8_e2.config(font=('arial', 24, 'bold'))
frame8_e2.grid(row=1, column=2, pady=15)

frame8_Btn_Entry1 = tk.Button(frame8, text='UPDATE', bg='cadet blue', fg='white', font=('arial', 14, 'bold'),
                              command=enter8, padx=15)

frame8_Btn_Back1 = tk.Button(frame8, text='LOG IN Page!', bg='cadet blue', fg='black', font=('arial', 14, 'bold'),
                             command=back2, padx=15)

frame8_Btn_Entry1.grid(row=0, column=3, sticky=N + E + W + S, padx=27, pady=10)
frame8_Btn_Back1.grid(row=1, column=3, sticky=N + E + W + S, padx=27, pady=10)

# ===================================================END FRAME 8=======================================================

# ===================================END VALUE UPDATE FRAME ============================================================


# ===================================SIGN UP FRAME =====================================================================
# =======================================FRAME 4 =======================================================================

def sign_up():

    def add_one(first, last, email, password):
        # For database connection
        # ===========================START---------------------------
        conn = sqlite3.connect('users.db')

        c = conn.cursor()

        # --------------------------------------FUNCTION END NOT CONNECTION-------------------------------

        c.execute(f"INSERT INTO user VALUES (?, ?, ?, ?)", (first, last, email, password))

        # ===================DATABASE CONNECTION CLOSE============================
        conn.commit()
        print(f'NEW REGISTERED INFORMATION: \n({frame4_e1.get()}, {frame4_e2.get()}, {frame4_e3.get()}, {frame4_e4.get()})')

        messagebox.showinfo('Successful', 'You Successfully Registered!')
        conn.close()

    add_one(frame4_e1.get(), frame4_e2.get(), frame4_e3.get(), frame4_e4.get())

    frame4_e1.delete(0, tk.END)
    frame4_e2.delete(0, tk.END)
    frame4_e3.delete(0, tk.END)
    frame4_e4.delete(0, tk.END)


def back1():
    # Exit from frame number2
    frame4.grid_forget()

    # Enter in frame number 3
    frame2.grid()


frame4_lbl1 = Label(frame4, text='First Name :', font=20, bg='cadet blue')
frame4_lbl1.grid(row=0, column=0, pady=15)
frame4_e1 = Entry(frame4, width=24, bd=3)
frame4_e1.config(font=('arial', 25, 'bold'))
frame4_e1.grid(row=0, column=2)

frame4_lbl2 = Label(frame4, text='Last Name :', font=20, bg='cadet blue')
frame4_lbl2.grid(row=1, column=0, padx=10)
frame4_e2 = Entry(frame4, width=24, bd=3)
frame4_e2.config(font=('arial', 24, 'bold'))
frame4_e2.grid(row=1, column=2, pady=15)

frame4_lbl3 = Label(frame4, text='Email :', font=20, bg='cadet blue')
frame4_lbl3.grid(row=2, column=0, pady=15)
frame4_e3 = Entry(frame4, width=24, bd=3)
frame4_e3.config(font=('arial', 25, 'bold'))
frame4_e3.grid(row=2, column=2)

frame4_lbl4 = Label(frame4, text='PASSWORD :', font=20, bg='cadet blue')
frame4_lbl4.grid(row=3, column=0, padx=10)
frame4_e4 = Entry(frame4, width=24, bd=3)
frame4_e4.config(font=('arial', 24, 'bold'))
frame4_e4.grid(row=3, column=2, pady=15)

frame4_Btn_Entry1 = tk.Button(frame4, text='ENTER', bg='cadet blue', fg='white', font=('arial', 14, 'bold'),
                              command=sign_up, padx=15)

frame4_Btn_Back1 = tk.Button(frame4, text='LOG IN Page!', bg='cadet blue', fg='black', font=('arial', 14, 'bold'),
                             command=back1, padx=15)

frame4_Btn_Entry1.grid(row=1, column=3, sticky=N + E + W + S, padx=27, pady=10)
frame4_Btn_Back1.grid(row=3, column=3, sticky=N + E + W + S, padx=27, pady=10)

# ==========================================END SIGN UP PAGE============================================================

# ======================================FRAME 2=========================================================================


def enter():

    # For database connection
    # ===========================START---------------------------
    conn = sqlite3.connect('C:/Users/HP/PycharmProjects/pythonProject/users.db')

    c = conn.cursor()

    c.execute("SELECT * FROM user")

    # --------------------------------------FUNCTION END NOT CONNECTION-------------------------------

    for row in c.fetchall():
        if row[0] == frame2_e1.get():
            if row[-1] == int(frame2_e2.get()):
                print(row[0:])
                messagebox.showinfo(title="WELCOME!", message=f"Welcome Back {row[0]}!")

                def next3():
                    # Exit from frame number2
                    frame2.grid_forget()

                    # Enter in frame number 3
                    frame3.grid()

                next3()

            else:
                print("Wrong Password!")
                messagebox.showerror(title="Error", message="Wrong Password!")
                break

    # print("Your name is not in user database.\nSo our kindly request to you please first register your data. Thank
    # You!")

    conn.commit()
    conn.close()

    frame2_e1.delete(0, tk.END)
    frame2_e2.delete(0, tk.END)


def sign_up_page():
    # Exit from frame number2
    frame2.grid_forget()

    # Enter in frame number 3
    frame4.grid()


def next5():
    frame2.grid_forget()

    frame5.grid()


label0 = Label(frame2, text='Login', font=('cursive', 20, 'bold'), fg='red')
label0.grid(row=2, column=2, padx=20, pady=20)

frame2_lbl1 = Label(frame2, text='ID :', font=20)
frame2_lbl1.grid(row=3, column=0, pady=25)
frame2_e1 = Entry(frame2, width=25)
frame2_e1.config(font=('arial', 25, 'bold'))
frame2_e1.grid(row=3, column=2)

frame2_lbl2 = Label(frame2, text='PASSWORD :', font=20)
frame2_lbl2.grid(row=4, column=0, padx=20)
frame2_e2 = Entry(frame2, width=25)
frame2_e2.config(font=('arial', 24, 'bold'))
frame2_e2.grid(row=4, column=2, pady=15)

frame2_Btn_Next1 = tk.Button(frame2, text='ENTER', bg='light gray', fg='green', font=('arial', 14, 'bold'),
                             command=enter, padx=15)

frame2_Btn_Exit1 = tk.Button(frame2, text='EXIT', bg='light gray', fg='red', font=('arial', 14, 'bold'),
                             command=root.quit, padx=15)

label_s = Label(frame2, text='If you are not registered in DEGREE App, \nThen You Click 👉', font=('cursive', 12, 'bold'),
                fg='gray')
label_s.grid(row=0, column=1, columnspan=2, padx=1, pady=20)

label_u = Label(frame2, text='If your any information is wrong here, \n👈Then You Click', font=('cursive', 12, 'bold'), fg='gray')

label_u.grid(row=5, column=1, columnspan=2, padx=1, pady=20)

frame2_Btn_signup = tk.Button(frame2, text='Sign Up', fg='blue', font=('arial', 12, 'bold'), command=sign_up_page, padx=10)
frame2_Btn_update = tk.Button(frame2, text='Update', fg='blue', font=('arial', 12, 'bold'), command=next5)

frame2_Btn_Next1.grid(row=3, column=3, sticky=N + E + W + S, padx=27, pady=15)
frame2_Btn_Exit1.grid(row=4, column=3, sticky=N + E + W + S, padx=27, pady=10)
frame2_Btn_signup.grid(row=0, column=3, sticky=N + E + W + S, padx=20, pady=10)
frame2_Btn_update.grid(row=5, column=0, sticky=N + E + W + S, padx=20, pady=10)

# =======================================THIRD FRAME===================================================================


def back():
    frame3.grid_forget()
    frame2.grid()
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    T2.delete("1.0", "end")


def button_clean():
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    T2.delete("1.0", "end")


# for entering input and label
L1 = tk.Label(frame3, text="Hour hand in integer(1-12).", bg="#ffd700")
L1.config(font=('arial', 18, 'bold'))
e1 = tk.Entry(frame3, width=12, fg='black', bg='#c0c0c0', text='Enter your watch hour hand position: ')
e1.config(font=('arial', 24, 'bold'))

L2 = tk.Label(frame3, text="Minute hand in integer(1-60).", bg="#ffd700")
L2.config(font=('arial', 18, 'bold'))
e2 = tk.Entry(frame3, width=12, fg='blue', bg='#c0c0c0', text='Enter your watch minute hand position: ')
e2.config(font=('arial', 24, 'bold'))

T2 = tk.Text(frame3, height=13, width=49, fg='blue', bg='#FFFFB3', font=('Courier', 20, 'bold'))

# Button
# Button for second page

btnExit2 = tk.Button(frame3, text="EXIT", padx=20, pady=6, bg='#ffd700', fg='red', command=root.quit)
btnExit2.config(font=('arial', 12, 'bold'))
button_clear = tk.Button(frame3, text="Clear", padx=20, pady=6, bg='#ffd700', fg='red', command=button_clean)
button_clear.config(font=('arial', 12, 'bold'))
button_back = tk.Button(frame3, text="Back", padx=20, pady=6, bg='#ffd700', fg='black', command=back)
button_back.config(font=('arial', 12, 'bold'))

# packing frame, widget and button.

# for grid
L1.grid(row=1, column=0)
e1.grid(row=1, column=1, columnspan=4, padx=20, pady=38)

L2.grid(row=2, column=0)
e2.grid(row=2, column=1, columnspan=4, padx=20, pady=20)

# For empty box
T2.grid(row=4, column=0, columnspan=2)

# Frame 2
frame2.grid()

# button for second page
# btnGet.grid(row=3, column=1)
button_clear.grid(row=3, column=0)
btnExit2.grid(row=5, column=0)
button_back.grid(row=5, column=1)


# This is the function of btnGet
# Insert in T box

def Calculate():
    T2.delete("1.0", "end")
    total = t_t2 - t_t1
    try:
        hour = int(int(e1.get()))
        print(f'Hour Hand: {hour}')
        minute = int(int(e2.get()))
        print(f'Minute Hand: {minute}')
        print('\n')
        if 0 < hour <= 12 and 0 < minute <= 60:
            result = (f'⁕ This is the angle between {hour} and {minute} \n\thands in degree. ⇒ '
                      f'\t\t\t\t{calculateangle(hour, minute)} \n\n⁕ Total calculating time. ⇒ \t\t\t\t\t{total}sec.')
        else:
            result = "Your Outputs are wrong.\nPlease enter the right input!"
    except ValueError as e:
        result = e

    T2.insert(tk.END, result)


# This is the button for calculation
btnGet = tk.Button(frame3, padx=20, pady=6, bg='#ffd700', text='Calculate', fg='green', command=Calculate)
btnGet.config(font=('arial', 12, 'bold'))

# button packing for calculation
btnGet.grid(row=3, column=1)


# End od loop
root.mainloop()
