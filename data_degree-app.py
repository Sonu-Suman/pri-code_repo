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


            def next():
                frame1.grid_forget()

                # THIS IS NEW PAGE -------------------------------------------------------------------------------------
                frame2.grid()

                # THIS IS PREVIOUS PAGE --------------------------------------------------------------------------------
                # frame3.grid()

            next()

        # HERE is there something



root = tk.Tk()
root.title("Degree Calculator")

root.maxsize(793, 762)

# Window
frame1 = tk.Frame(root, bg="black")
frame2 = tk.Frame(root)
frame3 = tk.Frame(root, bg="#ffd700")

# =====================================FIRST FRAME=====================================================================

# Logo
logo1 = Image.open('image/clock.png')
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

# For permanently selection
# def msg1():
#    messagebox.showinfo('information', 'Thank you')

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


# ======================================SECOND FRAME===================================================================

def enter():

    # For database connection
    # ===========================START---------------------------
    conn = sqlite3.connect('users.db')

    c = conn.cursor()
    c.execute("SELECT * FROM user")

    # --------------------------------------FUNCTION END NOT CONNECTION-------------------------------

    for row in c.fetchall():
        if row[0] == frame2_e1.get():
            if row[-1] == int(frame2_e2.get()):
                print(row[0:])

                def next1():
                    frame2.grid_forget()

                    frame3.grid()

                next1()

            else:
                print("Your password is wrong")
                break


    # print("Your name is not in user database.\nSo our kindly request to you please first register your data. Thank
    # You!")

    conn.commit()
    conn.close()

    frame2_e1.delete(0, tk.END)
    frame2_e2.delete(0, tk.END)


label0 = Label(frame2, text='Login', font=('cursive', 20, 'bold'), fg='red')
label0.grid(row=0, column=2, padx=20, pady=20)

lbl1 = Label(frame2, text='ID :', font=20)
lbl1.grid(row=1, column=0, pady=25)
frame2_e1 = Entry(frame2, width=25)
frame2_e1.config(font=('arial', 25, 'bold'))
frame2_e1.grid(row=1, column=2)

lbl2 = Label(frame2, text='PASSWORD :', font=20)
lbl2.grid(row=2, column=0, padx=20)
frame2_e2 = Entry(frame2, width=25)
frame2_e2.config(font=('arial', 24, 'bold'))
frame2_e2.grid(row=2, column=2, pady=15)



frame2_Btn_Next1 = tk.Button(frame2, text='ENTER', bg='light gray', fg='green', font=('arial', 14, 'bold'), command=enter, padx=15)

frame2_Btn_Exit1 = tk.Button(frame2, text='EXIT', bg='light gray', fg='red', font=('arial', 14, 'bold'), command=root.quit, padx=15)


frame2.grid()
frame2_Btn_Next1.grid(row=1, column=3, sticky=N + E + W + S, padx=27, pady=15)
frame2_Btn_Exit1.grid(row=2, column=3, sticky=N + E + W + S, padx=27, pady=10)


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


# for entering input and lable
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
"""
btnGet = tk.Button(frame2, padx=20, pady=6, text='Calculate', fg='green', command=Calculate)
btnGet.config(font=('arial', 12, 'bold'))"""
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
