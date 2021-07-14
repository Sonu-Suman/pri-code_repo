from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
from tkinter import ttk
import mysql.connector
from tkinter import filedialog
import os


class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry('1500x800')
        self.root.title('Student database')

        # Variable
        self.var_dpt = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_sem = StringVar()
        self.var_id = StringVar()
        self.var_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_adr = StringVar()
        self.var_teacher = StringVar()

        # 1st image on the screen
        img1 = Image.open('C:/Users/HP/PycharmProjects/Sublime_project/images/Rose2.jpg')
        img1 = img1.resize((500, 150), Image.ANTIALIAS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        self.btn_1 = Button(self.root, image=self.photoimg1, command=self.open_image, cursor='hand2')
        self.btn_1.place(x=0, y=0, width=500, height=150)

        # 2st image on the screen
        img2 = Image.open('C:/Users/HP/PycharmProjects/Sublime_project/images/rose1.jpg')
        img2 = img2.resize((500, 150), Image.ANTIALIAS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        self.btn_2 = Button(self.root, image=self.photoimg2, command=self.open_image_2, cursor='hand2')
        self.btn_2.place(x=500, y=0, width=500, height=150)

        # 3rd image on the screen
        img3 = Image.open('C:/Users/HP/PycharmProjects/Sublime_project/images/Rose5.jpg')
        img3 = img3.resize((500, 150), Image.ANTIALIAS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        self.btn_3 = Button(self.root, image=self.photoimg3, command=self.open_image_3, cursor='hand2')
        self.btn_3.place(x=1000, y=0, width=500, height=150)

        # Background image----------------------------------------------------------------
        img4 = Image.open('C:/Users/HP/PycharmProjects/Sublime_project/images/Rose4.jpg')
        img4 = img4.resize((1500, 650), Image.ANTIALIAS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        bg_label = Label(self.root, image=self.photoimg4, bd=2, relief=SUNKEN)
        bg_label.place(x=0, y=150, width=1500, height=650)

        lbl_title = Label(bg_label, text="STUDENT INFORMATION MANAGEMENT SYSTEM", font=('times new roman', 28, 'bold'),
                          fg='blue',
                          bg='white')
        lbl_title.place(x=0, y=0, width=1500, height=50)

        # frame on bg_label--------------------------------------------------------------------------
        manage_fr = Frame(bg_label, bd=2, relief=SUNKEN)
        manage_fr.place(x=15, y=60, width=1460, height=570)

        # left frame------------------------------------------------------------------------
        manage_left_fr = LabelFrame(manage_fr, bd=2, relief=RIDGE, padx=2, text="Student Information",
                                    font=('times new roman', 16, 'bold'), fg='gold', bg='white')
        manage_left_fr.place(x=10, y=10, width=700, height=540)

        img5 = Image.open('C:/Users/HP/PycharmProjects/Sublime_project/images/Rose3.jpg')
        img5 = img5.resize((1500, 650), Image.ANTIALIAS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        bg_label_left_fr = Label(manage_left_fr, image=self.photoimg5, bd=2, relief=SUNKEN)
        bg_label_left_fr.place(x=0, y=0, width=700, height=120)

        # current course label frame --------------------------------
        student_lbl_left_fr = LabelFrame(manage_left_fr, bd=2, relief=RIDGE, padx=2, text="Current course Information",
                                         font=('times new roman', 12, 'bold'), fg='gold', bg='white')
        student_lbl_left_fr.place(x=0, y=120, width=690, height=120)

        # Label department
        lbl_dpt = Label(student_lbl_left_fr, text='Department: ', font=('arial', 12, 'bold'), bg='white')
        lbl_dpt.grid(row=0, column=0, padx=5, sticky=W)

        dpt_combo = ttk.Combobox(student_lbl_left_fr, textvariable=self.var_dpt, font=('arial', 12, 'bold'), width=18,
                                 state='readonly')
        dpt_combo['value'] = ('Select department', 'Computer Sci.', 'Electronics Eng.', 'Electrical Eng.',
                              'Mechanical Eng.', 'Civil Eng.')
        dpt_combo.current(0)
        dpt_combo.grid(row=0, column=1, padx=5, pady=8, sticky=W)

        # Label Course---------------------------------------
        lbl_course = Label(student_lbl_left_fr, text='Course: ', font=('arial', 12, 'bold'), bg='white')
        lbl_course.grid(row=0, column=2, padx=5, sticky=W)

        course_combo = ttk.Combobox(student_lbl_left_fr, textvariable=self.var_course, font=('arial', 12, 'bold'),
                                    width=18, state='readonly')
        course_combo['value'] = ('Select course', 'FE', 'SE', 'TE', 'BE')
        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=5, pady=8, sticky=W)

        # Year---------------------------------------
        current_year = Label(student_lbl_left_fr, text='Current Year: ', font=('arial', 12, 'bold'), bg='white')
        current_year.grid(row=1, column=0, padx=5, sticky=W)

        current_year_combo = ttk.Combobox(student_lbl_left_fr, textvariable=self.var_year, font=('arial', 12, 'bold'),
                                          width=18, state='readonly')
        current_year_combo['value'] = ('Select Year', 'First yr.', 'Second yr.', 'Third yr.', 'Fourth yr.')
        current_year_combo.current(0)
        current_year_combo.grid(row=1, column=1, padx=5, pady=8, sticky=W)

        # Semester ----------------------------------------------------------
        lbl_semester = Label(student_lbl_left_fr, text='Semester: ', font=('arial', 12, 'bold'), bg='white')
        lbl_semester.grid(row=1, column=2, padx=5, sticky=W)

        semester_combo = ttk.Combobox(student_lbl_left_fr, textvariable=self.var_sem, font=('arial', 12, 'bold'),
                                      width=18, state='readonly')
        semester_combo['value'] = ('Select Semester', '1st Semester', '2nd Semester')
        semester_combo.current(0)
        semester_combo.grid(row=1, column=3, padx=5, pady=8, sticky=W)

        # student class Information details----------------------------------------
        student_class_lbl_left_fr = LabelFrame(manage_left_fr, bd=2, relief=RIDGE, padx=2,
                                               text="Class Course Information",
                                               font=('times new roman', 12, 'bold'), fg='red', bg='white')
        student_class_lbl_left_fr.place(x=0, y=240, width=690, height=200)

        student_id_lbl = Label(student_class_lbl_left_fr, font=('arial', 12, 'bold'), bg='white', text='Student Id: ')
        student_id_lbl.grid(row=0, column=0, padx=4, sticky=W)

        student_id_e = Entry(student_class_lbl_left_fr, textvariable=self.var_id, font=('arial', 12, 'bold'),
                             fg='cadet blue', bg='white')
        student_id_e.grid(row=0, column=1, padx=4, sticky=W)

        student_name_lbl = Label(student_class_lbl_left_fr, font=('arial', 12, 'bold'), bg='white',
                                 text='Student Name: ')
        student_name_lbl.grid(row=0, column=2, padx=4, sticky=W)

        student_name_e = Entry(student_class_lbl_left_fr, textvariable=self.var_name, font=('arial', 12, 'bold'),
                               fg='cadet blue', bg='white')
        student_name_e.grid(row=0, column=3, padx=4, sticky=W)

        class_division_lbl = Label(student_class_lbl_left_fr, font=('arial', 12, 'bold'), bg='white',
                                   text='Class Division: ')
        class_division_lbl.grid(row=1, column=0, padx=4, sticky=W)

        class_division_combo = ttk.Combobox(student_class_lbl_left_fr, textvariable=self.var_div,
                                            font=('arial', 12, 'bold'), width=18,
                                            state='readonly')
        class_division_combo['value'] = ('Class division', 'A', 'B', 'C')
        class_division_combo.current(0)
        class_division_combo.grid(row=1, column=1, padx=5, pady=8, sticky=W)

        roll_no_lbl = Label(student_class_lbl_left_fr, font=('arial', 12, 'bold'), bg='white', text='ROll No: ')
        roll_no_lbl.grid(row=1, column=2, padx=4, sticky=W)

        roll_no_e = Entry(student_class_lbl_left_fr, textvariable=self.var_roll, font=('arial', 12, 'bold'),
                          fg='cadet blue', bg='white')
        roll_no_e.grid(row=1, column=3, padx=4, sticky=W)

        gender_lbl = Label(student_class_lbl_left_fr, font=('arial', 12, 'bold'), bg='white', text='Gender: ')
        gender_lbl.grid(row=2, column=0, padx=4, sticky=W)

        gender_combo = ttk.Combobox(student_class_lbl_left_fr, textvariable=self.var_gender, font=('arial', 12, 'bold'),
                                    width=18, state='readonly')
        gender_combo['value'] = ('Select gender', 'Male', 'Female')
        gender_combo.current(0)
        gender_combo.grid(row=2, column=1, padx=5, pady=8, sticky=W)

        DOB_lbl = Label(student_class_lbl_left_fr, font=('arial', 12, 'bold'), bg='white', text='DOB: ')
        DOB_lbl.grid(row=2, column=2, padx=4, sticky=W)

        DOB_e = Entry(student_class_lbl_left_fr, textvariable=self.var_dob, font=('arial', 12, 'bold'),
                      fg='cadet blue', bg='white')
        DOB_e.grid(row=2, column=3, padx=4, sticky=W)

        email_lbl = Label(student_class_lbl_left_fr, font=('arial', 12, 'bold'), bg='white', text='Email: ')
        email_lbl.grid(row=3, column=0, padx=4, sticky=W)

        email_e = Entry(student_class_lbl_left_fr, textvariable=self.var_email, font=('arial', 12, 'bold'),
                        fg='cadet blue', bg='white')
        email_e.grid(row=3, column=1, padx=4, sticky=W)

        Phone_no_lbl = Label(student_class_lbl_left_fr, font=('arial', 12, 'bold'), bg='white', text='Phone No: ')
        Phone_no_lbl.grid(row=3, column=2, padx=4, sticky=W)

        Phone_no_e = Entry(student_class_lbl_left_fr, textvariable=self.var_phone, font=('arial', 12, 'bold'),
                           fg='cadet blue', bg='white')
        Phone_no_e.grid(row=3, column=3, padx=4, sticky=W)

        adrrs_lbl = Label(student_class_lbl_left_fr, font=('arial', 12, 'bold'), bg='white', text='Address: ')
        adrrs_lbl.grid(row=4, column=0, padx=4, sticky=W)

        adrrs_e = Entry(student_class_lbl_left_fr, textvariable=self.var_adr, font=('arial', 12, 'bold'),
                        fg='cadet blue', bg='white')
        adrrs_e.grid(row=4, column=1, padx=4, pady=8, sticky=W)

        teacher_name_lbl = Label(student_class_lbl_left_fr, font=('arial', 12, 'bold'), bg='white',
                                 text='Teacher name: ')
        teacher_name_lbl.grid(row=4, column=2, padx=4, sticky=W)

        teacher_name_e = Entry(student_class_lbl_left_fr, textvariable=self.var_teacher, font=('arial', 12, 'bold'),
                               fg='cadet blue', bg='white')
        teacher_name_e.grid(row=4, column=3, padx=4, pady=8, sticky=W)

        # Button frame--------------------
        btn_left_fr = LabelFrame(manage_left_fr, bd=2, relief=RIDGE, padx=2,
                                 font=('times new roman', 12, 'bold'), fg='red', bg='white')
        btn_left_fr.place(x=0, y=445, width=690, height=50)

        btn_save = Button(btn_left_fr, text="Save", font=('arial', 12, 'bold'), width=14, fg='white', bg='blue',
                          command=self.add_data)
        btn_save.grid(row=0, column=0, padx=10, pady=4, sticky=W)

        btn_update = Button(btn_left_fr, text="Update", command=self.update_data, font=('arial', 12, 'bold'), width=14, fg='white', bg='blue')
        btn_update.grid(row=0, column=1, padx=8, pady=4, sticky=W)

        btn_delete = Button(btn_left_fr, text="Delete", command=self.delete_data, font=('arial', 12, 'bold'), width=14, fg='white', bg='blue')
        btn_delete.grid(row=0, column=2, padx=8, pady=4, sticky=W)

        btn_reset = Button(btn_left_fr, text="Reset", command=self.reset_data, font=('arial', 12, 'bold'), width=14, fg='white', bg='blue')
        btn_reset.grid(row=0, column=3, padx=10, pady=4, sticky=W)

        # right frame------------------------------------------------------------------------
        manage_right_fr = LabelFrame(manage_fr, bd=2, relief=RIDGE, padx=2, text="Student Information",
                                     font=('times new roman', 16, 'bold'), fg='gold', bg='white')
        manage_right_fr.place(x=725, y=10, width=720, height=540)

        img6 = Image.open('C:/Users/HP/PycharmProjects/Sublime_project/images/Rose4.jpg')
        img6 = img6.resize((1500, 650), Image.ANTIALIAS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        bg_label_left_fr = Label(manage_right_fr, image=self.photoimg6, bd=2, relief=SUNKEN)
        bg_label_left_fr.place(x=0, y=0, width=720, height=180)

        # Search frame in right frame
        search_fr = LabelFrame(manage_right_fr, bd=2, relief=RIDGE, padx=2, text="Search Student Information",
                               font=('times new roman', 12, 'bold'), fg='blue', bg='white')
        search_fr.place(x=0, y=180, width=710, height=70)

        search_lbl = Label(search_fr, font=('arial', 12, 'bold'), bg='white', text='Search By : ')
        search_lbl.grid(row=0, column=0, padx=5, pady=8, sticky=W)

        # Search
        self.var_combo_search = StringVar()

        select_by_search_combo = ttk.Combobox(search_fr, textvariable=self.var_combo_search, font=('arial', 12, 'bold'), width=15, state='readonly')
        select_by_search_combo['value'] = ('Select option', 'Student_id', 'Name', 'Roll_no', 'Phone')
        select_by_search_combo.current(0)
        select_by_search_combo.grid(row=0, column=1, padx=5, pady=8)

        # search
        self.var_search = StringVar()

        search_by_e = Entry(search_fr, textvariable=self.var_search, font=('arial', 12, 'bold'), fg='cadet blue', bg='white')
        search_by_e.grid(row=0, column=2, padx=10, pady=8)

        btn_search_by = Button(search_fr, text="Search", command=self.search_data, font=('arial', 12, 'bold'), width=8, fg='white', bg='blue')
        btn_search_by.grid(row=0, column=3, padx=8, pady=8)

        btn_show_all = Button(search_fr, text="Show All", command=self.fetch_data, font=('arial', 12, 'bold'), width=8, fg='white', bg='blue')
        btn_show_all.grid(row=0, column=4, padx=8, pady=4)

        # --------------Student table and scrollbar------------------------
        table_fr = Frame(manage_right_fr, relief=RIDGE, bd=2)
        table_fr.place(x=0, y=252, width=710, height=250)

        scroll_x = ttk.Scrollbar(table_fr, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_fr, orient=VERTICAL)

        self.student_table = ttk.Treeview(table_fr,
                                          column=(
                                          'dpt', 'course', 'year', 'sem', 'id', 'name', 'div', 'roll', 'gender', 'dob',
                                          'email', 'phone', 'address', 'teacher'),
                                          xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading('dpt', text='Department')
        self.student_table.heading('course', text='Course')
        self.student_table.heading('year', text='Year')
        self.student_table.heading('sem', text='Semester')
        self.student_table.heading('id', text='Student Id')
        self.student_table.heading('name', text='Name')
        self.student_table.heading('div', text='Division')
        self.student_table.heading('roll', text='Roll No')
        self.student_table.heading('gender', text='Gender')
        self.student_table.heading('dob', text='DOB')
        self.student_table.heading('email', text='Email')
        self.student_table.heading('phone', text='Phone No')
        self.student_table.heading('address', text='Address')
        self.student_table.heading('teacher', text='Teacher  Name')

        self.student_table['show'] = 'headings'

        self.student_table.column('dpt', width=100)
        self.student_table.column('course', width=100)
        self.student_table.column('year', width=100)
        self.student_table.column('sem', width=100)
        self.student_table.column('id', width=100)
        self.student_table.column('name', width=100)
        self.student_table.column('div', width=100)
        self.student_table.column('roll', width=100)
        self.student_table.column('gender', width=100)
        self.student_table.column('dob', width=100)
        self.student_table.column('email', width=100)
        self.student_table.column('phone', width=100)
        self.student_table.column('address', width=100)
        self.student_table.column('teacher', width=100)

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind('<ButtonRelease>', self.get_cursor)
        self.fetch_data()


    def add_data(self):
        if self.var_dpt.get() == '' or self.var_email.get() == '' or self.var_id.get() == '' or self.var_name == '' or self.var_dob == '' or self.var_phone == '':
            messagebox.showerror('ERROR', 'All fields are required!')
        else:
            try:
                mydb = mysql.connector.connect(host='localhost', user='root', password='1234', database='customers')

                mycursor = mydb.cursor()
                mycursor.execute("INSERT INTO Student VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                                 (
                                     self.var_dpt.get(), self.var_course.get(), self.var_year.get(),
                                     self.var_sem.get(), self.var_id.get(), self.var_name.get(),
                                     self.var_div.get(), self.var_roll.get(), self.var_gender.get(),
                                     self.var_dob.get(), self.var_email.get(), self.var_phone.get(),
                                     self.var_adr.get(), self.var_teacher.get()
                                 ))
                mydb.commit()
                self.fetch_data()
                mydb.close()
                messagebox.showinfo("Success", "You are credential added successfully!", parent=self.root)
            except EXCEPTION as e:
                messagebox.showerror('ERROR', f'Due to: {str(e)}', parent=self.root)

    # Fetch function
    def fetch_data(self):
        mydb = mysql.connector.connect(host='localhost', user='root', password='1234', database='customers')
        mycursor = mydb.cursor()

        mycursor.execute("SELECT * FROM Student")
        data = mycursor.fetchall()
        if len(data) != 0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert('', END, values=i)
            mydb.commit()
        mydb.close()

    # Get Cursor
    def get_cursor(self, event=''):
        cursor_row = self.student_table.focus()
        content = self.student_table.item(cursor_row)
        data = content['values']
        
        self.var_dpt.set(data[0])
        self.var_course.set(data[1])
        self.var_year.set(data[2])
        self.var_sem.set(data[3])
        self.var_id.set(data[4])
        self.var_name.set(data[5])
        self.var_div.set(data[6])
        self.var_roll.set(data[7])
        self.var_gender.set(data[8])
        self.var_dob.set(data[9])
        self.var_email.set(data[10])
        self.var_phone.set(data[11])
        self.var_adr.set(data[12])
        self.var_teacher.set(data[13])

    # Update data in database
    def update_data(self):
        if self.var_dpt.get() == '' or self.var_email.get() == '' or self.var_id.get() == '' or self.var_name == '' or self.var_dob == '' or self.var_phone == '':
            messagebox.showerror('ERROR', 'All fields are required!')
        else:
            try:
                update = messagebox.askyesno('Update', 'Are you sure update this student information!', parent=self.root)
                if update > 0:
                    mydb = mysql.connector.connect(host='localhost', user='root', password='1234', database='customers')
                    mycursor = mydb.cursor()

                    mycursor.execute('UPDATE student SET Dpt=%s, Course=%s, Year=%s, Semester=%s, Name=%s, Division=%s,'
                                     'Roll_no=%s, Gender=%s, DOB=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s WHERE Student_id=%s', (
                        self.var_dpt.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_sem.get(),
                        self.var_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_adr.get(),
                        self.var_teacher.get(),
                        self.var_id.get()
                    ))
                else:
                    if not update:
                        return
                mydb.commit()
                self.fetch_data()
                mydb.close()

                messagebox.showinfo('Success', 'your student data updated successfully!', parent=self.root)
            except EXCEPTION as e:
                messagebox.showerror('ERROR', f'Due to: {str(e)}', parent=self.root)

    # Delete data in window and also dataset
    def delete_data(self):
        if self.var_id.get() == '' or self.var_name == '':
            messagebox.showerror('ERROR', 'Student id and Student name fields are required!', parent=self.root)
        else:
            try:
                delete = messagebox.askyesno('Delete information', "Are You sure you want to be delete this student information from database", parent=self.root)
                if delete >0:
                    mydb = mysql.connector.connect(host='localhost', user='root', password='1234', database='customers')
                    mycursor = mydb.cursor()

                    mycursor.execute('DELETE FROM Student WHERE Student_id=%s', (self.var_id.get(),))
                else:
                    if not delete:
                        return
                mydb.commit()
                self.fetch_data()
                mydb.close()

                messagebox.showinfo("DELETE", 'Student data deleted from database successfully!', parent=self.root)
            except EXCEPTION as e:
                messagebox.showerror('ERROR', f'Due to: {str(e)}', parent=self.root)

    # Reset
    def reset_data(self):
        self.var_dpt.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set('Select Year')
        self.var_sem.set('Select Semester')
        self.var_id.set('')
        self.var_name.set('')
        self.var_div.set('Select division')
        self.var_roll.set('')
        self.var_gender.set('Select gender')
        self.var_dob.set('')
        self.var_email.set('')
        self.var_phone.set('')
        self.var_adr.set('')
        self.var_teacher.set('')


    # Search data
    def search_data(self):
        if self.var_combo_search == '' or self.var_search == '':
            messagebox.showerror('Error', 'Please fill both fields')
        else:
            try:
                mydb = mysql.connector.connect(host='localhost', user='root', password='1234', database='customers')
                mycursor = mydb.cursor()

                mycursor.execute("SELECT * FROM Student WHERE "+str(self.var_combo_search.get())+" LIKE '%"+str(self.var_search.get())+"%'")
                data = mycursor.fetchall()
                if len(data) != 0:
                    self.student_table.delete(*self.student_table.get_children())
                    for i in data:
                        self.student_table.insert('', END, values=i)
                    mydb.commit()
                mydb.close()
            except EXCEPTION as e:
                messagebox.showerror('ERROR', f'Due to: {str(e)}', parent=self.root)

    # Open image
    def open_image(self):
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title='Open Images', filetype=(("JPG File", '*.jpg'), ("PNG File", '*.png'), ("ALL Files", '*.*')))
        img = Image.open(fln)
        img_8 = img.resize((500, 150), Image.ANTIALIAS)
        self.photoimg_8 = ImageTk.PhotoImage(img_8)
        self.btn_1.config(image=self.photoimg_8)


    def open_image_2(self):
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title='Open Images', filetype=(("JPG File", '*.jpg'), ("PNG File", '*.png'), ("ALL Files", '*.*')))
        img = Image.open(fln)
        img_9 = img.resize((500, 150), Image.ANTIALIAS)
        self.photoimg_9 = ImageTk.PhotoImage(img_9)
        self.btn_2.config(image=self.photoimg_9)


    def open_image_3(self):
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title='Open Images', filetype=(("JPG File", '*.jpg'), ("PNG File", '*.png'), ("ALL Files", '*.*')))
        img = Image.open(fln)
        img_10 = img.resize((500, 150), Image.ANTIALIAS)
        self.photoimg_10 = ImageTk.PhotoImage(img_10)
        self.btn_3.config(image=self.photoimg_10)


if __name__ == '__main__':
    root = Tk()
    obj = Student(root)
    root.mainloop()