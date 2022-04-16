from BillAppDatabase import Database
import tkinter as tk
from tkinter import *
from tkinter import messagebox
import datetime
import string
from random import *
from tkinter import scrolledtext
import random



class BillingWindow:

    def __init__(self):

        print("   _____________________  __           __   _               _                           _           __")
        print(
            "  //--------------------  ||           ||  | \\             / |           __            | \\          ||")
        print(
            " //                       ||           ||  ||\\\\           //||          //\\\\           ||\\\\         ||")
        print(
            "//                        ||           ||  || \\\\         // ||         //  \\\\          || \\\\        ||")
        print(
            "\\\\                        ||           ||  ||  \\\\       //  ||        //    \\\\         ||  \\\\       ||")
        print(
            " \\\\                       ||           ||  ||   \\\\     //   ||       //      \\\\        ||   \\\\      ||")
        print(
            "  \\\\__________________    ||           ||  ||    \\\\   //    ||      //        \\\\       ||    \\\\     ||")
        print(
            "   \\\\----------------\\\\   ||           ||  ||     \\\\_//     ||     //__________\\\\      ||     \\\\    ||")
        print(
            "                      \\\\  ||           ||  ||               ||    //------------\\\\     ||      \\\\   ||")
        print(
            "                       \\\\ ||           ||  ||               ||   //              \\\\    ||       \\\\  ||")
        print(
            "                       // \\\\           //  ||               ||  //                \\\\   ||        \\\\ ||")
        print(
            "                      //   \\\\         //   ||               || //                  \\\\  ||         \\\\||")
        print(
            " ____________________//     \\\\_______//    ||               ||//                    \\\\ ||          \\_|")
        print(
            " --------------------/       \\-------/                                                                    ")

        self.DB = Database()
        self.root = Tk()

        self.root.minsize(1440, 755)
        self.root.title("Billing System")

        # -----------------Title----------------------
        title = Label(self.root, text='Billing Software', bd=10, bg='cadet blue', fg='white', relief=GROOVE,
                      font=('Times New Roman', 32, 'bold'), pady=2)
        title.pack(fill=X)

        # ===============================VARIABLE======================================================
        # ----------------------For Customer---------------------
        self.customer_name = StringVar()
        self.customer_phone_no = StringVar()

        # -------------------for Product------------------------------
        self.product_code = IntVar()
        self.product_name = StringVar()
        self.product_quantity = StringVar()

        # ======================================================================================================================================
        # ---------------------------------------FRAME 1(MAIN FRAME)-----------------------------------------------------
        Customer_Section_frame = LabelFrame(self.root, text="Customers Details-", font=('arial', 12, 'bold'),
                                            fg='#ffd700', bg='cadet blue')
        Customer_Section_frame.place(x=2, y=76, relwidth=1)

        customer_name_label = Label(Customer_Section_frame, text="Customer Name:", font=('arial', 18, 'bold'),
                                    fg='white', bg='cadet blue')
        customer_name_label.grid(row=0, column=0, padx=20, pady=5)

        self.customer_name_entry1 = Entry(Customer_Section_frame, font=('arial', 14, 'bold'), bd=2, fg='black',
                                          bg='cadet blue', textvariable=self.customer_name)
        self.customer_name_entry1.grid(row=0, column=1, padx=20, pady=5)

        customer_phone_label = Label(Customer_Section_frame, text="Customer Phone no:", font=('arial', 18, 'bold'),
                                     fg='white', bg='cadet blue')
        customer_phone_label.grid(row=0, column=2, padx=20, pady=5)

        self.customer_phone_entry2 = Entry(Customer_Section_frame, font=('arial', 14, 'bold'), bd=2, fg='black',
                                           bg='cadet blue', textvariable=self.customer_phone_no)
        self.customer_phone_entry2.grid(row=0, column=3, padx=20, pady=5)

        # ---------------------------------------PRODUCT DETAILS SECTION---------------------------------------------------------

        Product_Section_frame = LabelFrame(self.root, text="Product Details-", font=('arial', 12, 'bold'), fg='#ffd700',
                                           bg='cadet blue')
        Product_Section_frame.place(x=2, y=150, relwidth=1)

        Product_code_label = Label(Product_Section_frame, text="Product Code:", font=('arial', 18, 'bold'), fg='white',
                                   bg='cadet blue')
        Product_code_label.grid(row=0, column=0, padx=20, pady=5)

        self.Product_code_entry1 = Entry(Product_Section_frame, font=('arial', 14, 'bold'), bd=2, fg='black',
                                         bg='cadet blue', textvariable=self.product_code)
        self.Product_code_entry1.grid(row=0, column=1, padx=20, pady=5)

        Product_name_label = Label(Product_Section_frame, text="Product Name:", font=('arial', 18, 'bold'), fg='white',
                                   bg='cadet blue')
        Product_name_label.grid(row=1, column=0, padx=20, pady=5)

        self.Product_name_entry2 = Entry(Product_Section_frame, font=('arial', 14, 'bold'), bd=2, fg='black',
                                         bg='cadet blue', textvariable=self.product_name)
        self.Product_name_entry2.grid(row=1, column=1, padx=20, pady=5)

        Product_quantity_label = Label(Product_Section_frame, text="Product Quantity:", font=('arial', 18, 'bold'),
                                       fg='white', bg='cadet blue')
        Product_quantity_label.grid(row=2, column=0, padx=20, pady=5)

        self.Product_quantity_entry3 = Entry(Product_Section_frame, font=('arial', 14, 'bold'), bd=2, fg='black',
                                             bg='cadet blue', textvariable=self.product_quantity)
        self.Product_quantity_entry3.grid(row=2, column=1, padx=20, pady=5)

        self.Product_exit1 = Button(Product_Section_frame, text='EXIT', bg='cadet blue', fg='red',
                                    font=('arial', 14, 'bold'), padx=5, pady=0, command=self.root.quit)
        self.Product_exit1.grid(row=7, column=1, sticky=E + S)

        self.Product_code_show = Button(Product_Section_frame, text="Find Product Code", font=('arial', 14, 'bold'),
                                        fg='black', bg='cadet blue', command=self.search_item)
        self.Product_code_show.grid(row=7, column=0, sticky=S + W)

        # ------------------------------------------------BILLING WINDOW------------------------------------------------------
        self.billing_window = scrolledtext.ScrolledText(Product_Section_frame, font=('arial', 12, 'bold'), wrap=tk.WORD,
                                                        bd=2, fg='black', bg='white', height=23, width=96,
                                                        state=DISABLED)
        self.billing_window.grid(row=1, rowspan=7, column=2, columnspan=3)

        title2 = Label(Product_Section_frame, text='Bill', bd=5, bg='light gray', fg='black', width=35, relief=GROOVE,
                       font=('Times New Roman', 31, 'bold'))
        title2.grid(row=0, column=2, columnspan=3)

        # ---------------------------------------------BUTTONBAR SECTION------------------------------------------------
        Button_bar_frame = LabelFrame(self.root, text="Updating & Billing function-", font=('arial', 12, 'bold'),
                                      fg='#ffd700', bg='cadet blue', bd=5)
        Button_bar_frame.place(x=2, y=680, relwidth=1, height=120)

        product_quantity1_label = Label(Button_bar_frame, fg='white', bg='cadet blue')
        product_quantity1_label.grid(row=0, column=0)

        # _----------------------This is the white button bar grid under the BUTTONBAR --------------------------------------------

        White_Button_grid = LabelFrame(self.root, font=('arial', 12, 'bold'), fg='#ffd700', bg='white', bd=2)
        White_Button_grid.place(x=2, y=700, relwidth=1)

        # ----------------------------------------BUTTONS-----------------------------------------------------------------------

        self.new_product_entry_button = Button(White_Button_grid, text='New Stock Adding', bg='cadet blue', fg='white',
                                               font=('arial', 12, 'bold'), padx=10, pady=8,
                                               command=self.new_product_adding)
        self.new_product_entry_button.grid(row=0, column=0, padx=10)

        self.update_product_quantity_button = Button(White_Button_grid, text='Update Quantity', bg='cadet blue',
                                                     fg='white', font=('arial', 12, 'bold'), padx=10, pady=8,
                                                     command=self.update_product_quantity_labelframe)
        self.update_product_quantity_button.grid(row=0, column=1, padx=10)

        self.update_price_button = Button(White_Button_grid, text='Update Price', bg='cadet blue', fg='white',
                                          font=('arial', 12, 'bold'), padx=10, pady=8,
                                          command=self.update_price_for_existing_product)
        self.update_price_button.grid(row=0, column=2, padx=10)

        self.delete_product_button = Button(White_Button_grid, text='Delete Stock', bg='cadet blue', fg='white',
                                            font=('arial', 12, 'bold'), padx=10, pady=8, command=self.remove_product)
        self.delete_product_button.grid(row=0, column=3, padx=10)

        self.add_to_bill_button = Button(White_Button_grid, text='New Bill', bg='cadet blue', fg='white',
                                         font=('arial', 12, 'bold'), padx=10, pady=8, command=self.add_product)
        self.add_to_bill_button.grid(row=0, column=4, padx=30)

        self.remove_from_bill_button = Button(White_Button_grid, text='Remove From Bill', bg='cadet blue', fg='white',
                                              font=('arial', 12, 'bold'), padx=10, pady=8,
                                              command=self.remove_product_from_bill)
        self.remove_from_bill_button.grid(row=0, column=5, padx=20)

        self.next_entry_button = Button(White_Button_grid, text='Next Item', bg='cadet blue', fg='white',
                                        font=('arial', 12, 'bold'), padx=10, pady=8,
                                        command=self.next_product_entry_in_bill)
        self.next_entry_button.grid(row=0, column=6, padx=20)

        self.generate_or_print_bill_button = Button(White_Button_grid, text='Print Bill', bg='cadet blue', fg='white',
                                                    font=('arial', 12, 'bold'), padx=10, pady=8,
                                                    command=self.bill_generate)
        self.generate_or_print_bill_button.grid(row=0, column=7, padx=20)

        self.clear_button = Button(White_Button_grid, text='CLEAR', bg='cadet blue', fg='red',
                                   font=('arial', 12, 'bold'), padx=10, pady=8, command=self.clear)
        self.clear_button.grid(row=0, column=8, padx=20)

        # ------------------------mainloop------------------------
        self.root.mainloop()

    
    # ==================================DISABLE BUTTON UPON REQUIREMENT+++++================================================

    def disable_button(self):
        self.new_product_entry_button.configure(state=DISABLED)
        self.update_product_quantity_button.configure(state=DISABLED)
        self.update_price_button.configure(state=DISABLED)
        self.delete_product_button.configure(state=DISABLED)
        self.add_to_bill_button.configure(state=DISABLED)
        self.remove_from_bill_button.configure(state=DISABLED)
        self.next_entry_button.configure(state=DISABLED)
        self.generate_or_print_bill_button.configure(state=DISABLED)
        self.clear_button.configure(state=DISABLED)
        self.customer_name_entry1.config(state=DISABLED)
        self.customer_phone_entry2.config(state=DISABLED)
        self.Product_code_entry1.config(state=DISABLED)
        self.Product_name_entry2.config(state=DISABLED)
        self.Product_quantity_entry3.config(state=DISABLED)
        self.Product_exit1.config(state=DISABLED)


    # ==================================ABLE BUTTON UPON REQUIREMENT+++++================================================

    def able_button(self):
        self.new_product_entry_button.configure(state=NORMAL)
        self.update_product_quantity_button.configure(state=NORMAL)
        self.update_price_button.configure(state=NORMAL)
        self.delete_product_button.configure(state=NORMAL)
        self.add_to_bill_button.configure(state=NORMAL)
        self.remove_from_bill_button.configure(state=NORMAL)
        self.next_entry_button.configure(state=NORMAL)
        self.generate_or_print_bill_button.configure(state=NORMAL)
        self.clear_button.configure(state=NORMAL)
        self.customer_name_entry1.config(state=NORMAL)
        self.customer_phone_entry2.config(state=NORMAL)
        self.Product_code_entry1.config(state=NORMAL)
        self.Product_name_entry2.config(state=NORMAL)
        self.Product_quantity_entry3.config(state=NORMAL)
        self.Product_exit1.config(state=NORMAL)


    # ============================================For New Product Adding================================================
    def new_product_adding(self):
        self.new_product_adding_frame = Frame(self.root, bg='cadet blue')
        self.new_product_adding_frame.pack()

        self.disable_button()

        new_product_adding_label = Label(self.new_product_adding_frame, text="NEW PRODUCT REGISTRATION",
                                         font=('arial', 18, 'bold'), fg='#ffd700', bg='cadet blue')
        new_product_adding_label.grid(row=0, column=0, padx=20, pady=5)

        product_code2_label = Label(self.new_product_adding_frame, text="Product Code:", font=('arial', 18, 'bold'),
                                    fg='white', bg='cadet blue')
        product_code2_label.grid(row=1, column=0, padx=20, pady=5)

        product_code2_label_entry1 = Label(self.new_product_adding_frame,
                                           text='Your product id generated after your submitting \nproduct details, Thank you!',
                                           font=('arial', 14, 'bold'), bd=2, fg='gold', bg='cadet blue')
        product_code2_label_entry1.grid(row=1, column=1, padx=20, pady=5)

        product_name2_label = Label(self.new_product_adding_frame, text="Product Name:", font=('arial', 18, 'bold'),
                                    fg='white', bg='cadet blue')
        product_name2_label.grid(row=2, column=0, padx=20, pady=5)

        self.product_name2_entry2 = Entry(self.new_product_adding_frame, font=('arial', 14, 'bold'), bd=2, fg='black',
                                          bg='cadet blue')
        self.product_name2_entry2.grid(row=2, column=1, padx=20, pady=5)

        product_quantity2_label = Label(self.new_product_adding_frame, text="Product Quantity:",
                                        font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
        product_quantity2_label.grid(row=3, column=0, padx=20, pady=5)

        self.product_quantity2_entry3 = Entry(self.new_product_adding_frame, font=('arial', 14, 'bold'), bd=2,
                                              fg='black', bg='cadet blue')
        self.product_quantity2_entry3.grid(row=3, column=1, padx=20, pady=5)

        product_price2_label = Label(self.new_product_adding_frame, text="Product Price:", font=('arial', 18, 'bold'),
                                     fg='white', bg='cadet blue')
        product_price2_label.grid(row=4, column=0, padx=20, pady=5)

        self.product_price2_entry4 = Entry(self.new_product_adding_frame, font=('arial', 14, 'bold'), bd=2, fg='black',
                                           bg='cadet blue')
        self.product_price2_entry4.grid(row=4, column=1, padx=20, pady=5)

        # =================BUTTON FOR CREATING NEW DATA============================================================

        self.new_product_adding_button = Button(self.new_product_adding_frame, text='REGISTER', bg='cadet blue',
                                                fg='white', font=('arial', 14, 'bold'), padx=15,
                                                command=self.adding_new_product_into_database)
        self.new_product_adding_button.grid(row=4, column=3, sticky=N + E + W + S, padx=27, pady=10)

        self.new_product_adding_frame_exit_button = Button(self.new_product_adding_frame, text='EXIT', bg='cadet blue',
                                                           fg='red', font=('arial', 14, 'bold'), padx=15,
                                                           command=self.new_product_adding_frame_exit)
        self.new_product_adding_frame_exit_button.grid(row=5, column=3, sticky=N + E + W + S, padx=27, pady=10)

    # ---------------------------------------------------------------------------------------------------------------------


    def new_product_adding_frame_exit(self):
        self.new_product_adding_frame.destroy()
        self.able_button()


    def adding_new_product_into_database(self):
        # product_id = ''.join(list(random.choice(string.ascii_letters) for i in range(2))) + str(random.randint(1000, 9999))
        self.product_id = random.randint(10000, 99999)
        try:
            self.DB.adding_information(self.product_id, (self.product_name2_entry2.get()).upper(),
                                       self.product_quantity2_entry3.get(), self.product_price2_entry4.get())
        except:
            messagebox.showerror('PRODUCT CODE REGISTERED',
                                 f'This product={(self.product_name2_entry2.get()).upper()} is already registered!')
            self.new_product_adding()

        self.new_product_adding_frame.pack_forget()
        # p_code2_e1.delete(0, tk.END)
        self.product_name2_entry2.delete(0, tk.END)
        self.product_quantity2_entry3.delete(0, tk.END)
        self.product_price2_entry4.delete(0, tk.END)

        self.able_button()

    # ==============================Now totally completed function for adding new product===========================================================


    # ==================================================For Clear Bill Window------======================================================================
    def clear(self):
        self.billing_window.delete("1.0", "end")
        self.Product_code_entry1.delete(0, tk.END)
        self.customer_name_entry1.delete(0, tk.END)
        self.customer_phone_entry2.delete(0, tk.END)
        self.Product_name_entry2.delete(0, tk.END)
        self.Product_quantity_entry3.delete(0, tk.END)
        self.billing_window.config(state=NORMAL)
        self.billing_window.delete("1.0", "end")
        self.billing_window.config(state=DISABLED)

    # -------------------------------------------------------------------------------------------------------------------------------------------------------


    # ==================IF YOU DON'T KNOW PRODUCT CODE THEN YOU SEARCH HERE================================================
    def search_item(self):
        self.Search_frame = Toplevel(self.root, bg='cadet blue')
        self.Search_frame.title('Search product from product list')
        self.Search_frame.geometry('500x340')

        self.Search_frame_label = LabelFrame(self.Search_frame, text="ENTER YOUR ITEM NAME HERE-",
                                             font=('TIMES NEW ROMAN', 20, 'bold'), fg='gold', bg='cadet blue')
        self.Search_frame_label.place(x=0, y=10, relwidth=1, height=340)

        self.search_box = Entry(self.Search_frame_label, font=('arial', 20, 'bold'), bd=2, fg='black', bg='cadet blue',
                                width=24)
        self.search_box.grid(row=0, column=0, padx=15, pady=20)

        self.search_button = Button(self.Search_frame_label, text='SEARCH', font=('arial', 12, 'bold'), fg='blue',
                                    bg='cadet blue', command=self.show_product_code)
        self.search_button.grid(row=1, column=1, padx=5, pady=10)

        self.exit_button = Button(self.Search_frame_label, text='EXIT', font=('arial', 12, 'bold'), fg='red',
                                  bg='cadet blue', command=self.Search_frame.destroy)
        self.exit_button.grid(row=1, column=0, sticky=W)

        self.command_label = Label(self.Search_frame_label, text='', font=('arial', 20, 'bold'), fg='white',
                                   bg='cadet blue')
        self.command_label.grid(row=2, column=0, sticky=W)

        self.result_label = Label(self.Search_frame_label, text='', font=('arial', 20, 'bold'), fg='gold',
                                  bg='cadet blue')
        self.result_label.grid(row=2, column=1)


    def show_product_code(self):
        for i in self.DB.search_product_code(self.search_box.get()):
            self.command_label.config(text='Product Code: ')
            self.result_label.config(text=f"{i[0]}")

    # ------------------------------------------------------------End this searching----------------------------------------------------------------


    # ===============================================UPDATING PRODUCT QUANTITY==========================================================================
    def update_product_quantity_labelframe(self):
        self.update_product_quantity_frame = Frame(self.root, bg='cadet blue')
        self.update_product_quantity_frame.pack()

        self.disable_button()

        self.update_product_quantity_frame_label = Label(self.update_product_quantity_frame, text="UPDATE STOCK",
                                                         font=('arial', 18, 'bold'), fg='#ffd700', bg='cadet blue')
        self.update_product_quantity_frame_label.grid(row=0, column=0, padx=20, pady=5)

        self.product_code3_label = Label(self.update_product_quantity_frame, text="Product Code:",
                                         font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
        self.product_code3_label.grid(row=1, column=0, padx=20, pady=5)

        self.product_code3_entry1 = Entry(self.update_product_quantity_frame, font=('arial', 14, 'bold'), bd=2,
                                          fg='black', bg='cadet blue')
        self.product_code3_entry1.grid(row=1, column=1, padx=20, pady=5)

        self.product_quantity3_label = Label(self.update_product_quantity_frame, text="Product Quantity:",
                                             font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
        self.product_quantity3_label.grid(row=2, column=0, padx=20, pady=5)

        self.product_quantity3_entry2 = Entry(self.update_product_quantity_frame, font=('arial', 14, 'bold'), bd=2,
                                              fg='black', bg='cadet blue')
        self.product_quantity3_entry2.grid(row=2, column=1, padx=20, pady=5)

        # =================BUTTON FOR UPDATING NEW DATA============================================================

        self.update_product_quantity_button = tk.Button(self.update_product_quantity_frame, text='Update Quantity',
                                                        bg='cadet blue', fg='white', font=('arial', 14, 'bold'),
                                                        padx=15, command=self.update_product_quantity)
        self.update_product_quantity_button.grid(row=2, column=3, sticky=N + E + W + S, padx=27, pady=10)

        self.update_product_quantity_exit_button = tk.Button(self.update_product_quantity_frame, text='EXIT',
                                                             bg='cadet blue', fg='red', font=('arial', 14, 'bold'),
                                                             padx=15, command=self.update_product_quantity_frame_exit)
        self.update_product_quantity_exit_button.grid(row=3, column=3, sticky=N + E + W + S, padx=27, pady=10)


    def update_product_quantity(self):
        try:
            self.DB.check_product(self.product_code3_entry1.get(), self.product_quantity3_entry2.get())
        except:
            messagebox.showerror("Can't Find", "Your Product id doesn't match anyone")

        self.product_code3_entry1.delete(0, tk.END)
        self.product_quantity3_entry2.delete(0, tk.END)
        self.update_product_quantity_frame.pack_forget()
        messagebox.showinfo("Successful", "Your Product Quantity Successfully updated")

        self.able_button()


    def update_product_quantity_frame_exit(self):
        self.update_product_quantity_frame.destroy()
        self.able_button()

    # -------------------------------------------ending updating quantity of product--------------------------------------------------------------------------


    # ======================================Updating product price=============================================================================================
    def update_price_for_existing_product(self):
        self.update_price_labelframe = Frame(self.root, bg='cadet blue')
        self.update_price_labelframe.pack()

        self.disable_button()

        self.update_price_label = Label(self.update_price_labelframe, text="UPDATE PRICE", font=('arial', 18, 'bold'),
                                        fg='#ffd700', bg='cadet blue')
        self.update_price_label.grid(row=0, column=0, padx=20, pady=5)

        self.product_code4_label = Label(self.update_price_labelframe, text="Product Code:", font=('arial', 18, 'bold'),
                                         fg='white', bg='cadet blue')
        self.product_code4_label.grid(row=1, column=0, padx=20, pady=5)

        self.product_code4_entry1 = Entry(self.update_price_labelframe, font=('arial', 14, 'bold'), bd=2, fg='black',
                                          bg='cadet blue')
        self.product_code4_entry1.grid(row=1, column=1, padx=20, pady=5)

        self.product_price4_label = Label(self.update_price_labelframe, text="Product Price:",
                                          font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
        self.product_price4_label.grid(row=2, column=0, padx=20, pady=5)

        self.product_price4_entry2 = Entry(self.update_price_labelframe, font=('arial', 14, 'bold'), bd=2, fg='black',
                                           bg='cadet blue')
        self.product_price4_entry2.grid(row=2, column=1, padx=20, pady=5)

        # =================BUTTON FOR UPDATING NEW DATA============================================================
        self.update_price_button = tk.Button(self.update_price_labelframe, text='UPDATE PRICE', bg='cadet blue',
                                             fg='white', font=('arial', 14, 'bold'), padx=15, command=self.update_price)
        self.update_price_button.grid(row=2, column=3, sticky=N + E + W + S, padx=27, pady=10)

        self.update_price_exit_button = tk.Button(self.update_price_labelframe, text='EXIT', bg='cadet blue', fg='red',
                                                  font=('arial', 14, 'bold'), padx=15,
                                                  command=self.update_price_frame_exit)
        self.update_price_exit_button.grid(row=3, column=3, sticky=N + E + W + S, padx=27, pady=10)


    def update_price(self):
        try:
            self.DB.updating_price_in_database(self.product_code4_entry1.get(), self.product_price4_entry2.get())
        except:
            messagebox.showerror("Can't find", "Your Product id doesn't match anyone")

        self.product_code4_entry1.delete(0, tk.END)
        self.product_price4_entry2.delete(0, tk.END)
        self.update_price_labelframe.pack_forget()

        self.able_button()


    def update_price_frame_exit(self):
        self.update_price_labelframe.destroy()
        self.able_button()

    # -------------------------------------Ending updating product price--------------------------------------------------------------------------------


    # ===========================================DELETE PRODUCT FROM DATABASE==============================================================

    def remove_product(self):
        self.remove_product_labelframe = Frame(self.root, bg='cadet blue')
        self.remove_product_labelframe.pack()

        self.disable_button()

        self.remove_product_label = Label(self.remove_product_labelframe, text="DELETE STOCK",
                                          font=('arial', 18, 'bold'), fg='#ffd700', bg='cadet blue')
        self.remove_product_label.grid(row=0, column=0, padx=20, pady=5)

        self.product_code5_label = Label(self.remove_product_labelframe, text="Product Code:",
                                         font=('arial', 18, 'bold'), fg='white', bg='cadet blue')
        self.product_code5_label.grid(row=1, column=0, padx=20, pady=5)

        self.product_code5_entry1 = Entry(self.remove_product_labelframe, font=('arial', 14, 'bold'), bd=2, fg='black',
                                          bg='cadet blue', textvariable=StringVar())
        self.product_code5_entry1.grid(row=1, column=1, padx=20, pady=5)

        # =================BUTTON FOR DELETE DATA======================================================================

        self.remove_product_button = tk.Button(self.remove_product_labelframe, text='DELETE', bg='cadet blue',
                                               fg='white', font=('arial', 14, 'bold'), padx=15,
                                               command=self.delete_product)
        self.remove_product_button.grid(row=1, column=2, sticky=N + E + W + S, padx=7, pady=10)

        self.delete_product_labelframe_exit_button = tk.Button(self.remove_product_labelframe, text='EXIT',
                                                               bg='cadet blue', fg='red', font=('arial', 14, 'bold'),
                                                               padx=15, command=self.remove_product_frame_exit)
        self.delete_product_labelframe_exit_button.grid(row=2, column=2, sticky=N + E + W + S, padx=7, pady=10)


    def remove_product_frame_exit(self):
        self.remove_product_labelframe.destroy()
        self.able_button()


    def delete_product(self):
        try:
            self.DB.deleting_product_command(self.product_code5_entry1.get())
        except:
            messagebox.showerror("Can't find", "Your Product id doesn't match anyone")

        self.product_code5_entry1.delete(0, tk.END)
        self.remove_product_labelframe.pack_forget()
        messagebox.showinfo("Successfully", "Item successfully remove from you product database.")

        self.able_button()

    # -----------------------------------------Ending removing product------------------------------------------------------------------


    # ==========================================NEXT PRODUCT ADDING IN BILLING LIST=======================================================
    def next_product_entry_in_bill(self):
        self.billing_window.config(state=NORMAL)
        l = []
        for i in self.DB.product_id_from_db():
            l.append(int(i[0]))

        if int(self.Product_code_entry1.get()) in l:
            product_price1 = self.DB.database_call(self.Product_code_entry1.get())
            product_amount = int(product_price1[0][3]) * int(self.Product_quantity_entry3.get())

            customer_data = self.DB.last_current_customer(self.customer_name_entry1.get(),
                                                          self.customer_phone_entry2.get())
            print(customer_data, "line 476")
            for i in customer_data:
                customer_id = i[0]

                total_number_of_item_purchased_by_customer = (int(i[4]) + 1)

                items_and_no_of_items_purchased_by_customer = eval(i[5])

                items_and_no_of_items_purchased_by_customer[int(self.Product_code_entry1.get())] = int(
                    self.Product_quantity_entry3.get())

                total_amount = int(i[6]) + product_amount

                self.DB.adding_customer_with_purchased_item(total_number_of_item_purchased_by_customer,
                                                            items_and_no_of_items_purchased_by_customer, total_amount,
                                                            customer_id)

            if int(product_price1[0][2]) >= int(self.Product_quantity_entry3.get()):

                result_row = f"\n{product_price1[0][1]}\t\t\t\t    {self.Product_quantity_entry3.get()}\t\t\t\t{product_price1[0][3]}\t\t\t    {product_amount}"

                self.billing_window.insert(tk.END, result_row)
            else:
                messagebox.showinfo('QUANTITY EXCESS', 'Your product quantity is high from our store!')
        else:
            messagebox.showerror("PRODUCT CODE ERROR", "Please select right product code!")

        self.billing_window.config(state=DISABLED)

        self.Product_quantity_entry3.delete(0, tk.END)
        self.Product_name_entry2.delete(0, tk.END)
        self.Product_code_entry1.delete(0, tk.END)


    # ================================Remove product from bill=========================================================================
    def remove_product_from_bill(self):
        specific_customer_data = self.DB.last_current_customer(self.customer_name_entry1.get(),
                                                               self.customer_phone_entry2.get())  # sd
        recent_item_purchased_by_customer = eval(specific_customer_data[0][5])  # sp

        li = []
        for key, values in recent_item_purchased_by_customer.items():
            li.append(key)

        if int(self.Product_code_entry1.get()) in li:
            more_specific_customer_data = \
            self.DB.last_current_customer(self.customer_name_entry1.get(), self.customer_phone_entry2.get())[-1]
            # sp1 = eval(sd1[0][5])
            just_recent_item_purchased_by_customer = eval(more_specific_customer_data[5])
            for key1, values1 in just_recent_item_purchased_by_customer.items():
                if key1 == int(self.Product_code_entry1.get()):
                    value = values1 - int(self.Product_quantity_entry3.get())
                    just_recent_item_purchased_by_customer[int(self.Product_code_entry1.get())] = value

                    updated_customer_data = self.DB.Updating_just_recent_customer_data(key1)

                    # total_amount = int(sd1[0][6]) - (int(am[0][3]) * int(p_quantity_e3.get()))
                    total_amount = int(more_specific_customer_data[6]) - (
                                int(updated_customer_data[0][3]) * int(self.Product_quantity_entry3.get()))

                    self.DB.totaly_update_customer_data(just_recent_item_purchased_by_customer, total_amount,
                                                        more_specific_customer_data)
        else:
            messagebox.showerror("NOT IN SHOPPING LIST", 'YOU HAD NOT PURCHASED THIS ITEM!')

        self.Product_quantity_entry3.delete(0, tk.END)
        self.Product_name_entry2.delete(0, tk.END)
        self.Product_code_entry1.delete(0, tk.END)


    # =============================================some useful small attribute=============================================
    def some_useful_attribute(self):
        # =========================DATE AND TIME===============================================================================

        useful_attribute_list = []
        useful_attribute_list.clear()

        now = datetime.datetime.now()
        f_date = now.strftime("%H:%M:%S")

        useful_attribute_list.append(f_date)

        dt = datetime.date.today()
        useful_attribute_list.append(dt)

        # ================================FOR BILL NUMBER=====================================================================
        ascii_char_and_digits = string.ascii_letters + string.digits

        bill_no = "".join(choice(ascii_char_and_digits) for x in range(randint(24, 25)))
        useful_attribute_list.append(bill_no)

        return useful_attribute_list


    # ================================================ADDING PRODUCT IN BILL==================================================================================
    def add_product(self):
        useful = self.some_useful_attribute()
        bill_no = useful[-1]
        date = useful[-2]
        time = useful[0]

        self.some_useful_attribute()
        self.billing_window.config(state=NORMAL)

        self.billing_window.delete("1.0", "end")
        if (self.customer_name_entry1.get() != '') or (self.customer_phone_entry2.get() != ''):
            if (self.customer_phone_entry2.get()).isdigit():
                if len(self.customer_phone_entry2.get()) == 10:

                    list_of_product_id = []
                    for i in self.DB.product_id_from_db():
                        list_of_product_id.append(int(i[0]))

                    if int(self.Product_code_entry1.get()) in list_of_product_id:
                        try:
                            # print(self.DB.database_call(self.Product_code_entry1.get())[0][3])
                            product_price2 = self.DB.database_call(self.Product_code_entry1.get())
                            product_amount = int(product_price2[0][3]) * int(self.Product_quantity_entry3.get())

                            product_code = int(self.Product_code_entry1.get())
                            product_quantity = int(self.Product_quantity_entry3.get())

                            product_code_and_product_quantity = {product_code: product_quantity}
                            item_count = 1

                            """
                            mycursor.execute(f"SELECT * FROM customer WHERE name={c_name_e1.get()} AND phone_no={c_phone_e2.get()}")
                        
                            for i in mycursor.fetchall():
                                s2 = i[0]
                            
                            for_calling_customer_database(s2)"""
                            if int(product_price2[0][2]) >= int(self.Product_quantity_entry3.get()):
                                result_bill = (
                                    f"\t\t\t\tWELCOME IN KANHA COMPLEX\nDate :  {date}\t\t\t\t\t\t\t\t\t\t   Time : {time}\nBill Number : {bill_no}" \
                                    f"\nCustomer name :  {self.customer_name_entry1.get()}\nCustomer Phone Number :  {self.customer_phone_entry2.get()}" \
                                    f"\n================================================================================================" \
                                    f"\nPRODUCT\t\t\t\tQUANTITY\t\t\t\tPRODUCT\t\t\tAMOUNT" \
                                    f"\nNAME\t\t\t\t\t\t\t\tPRICE(in ₹)\t\t\t  (in ₹)\n----------------------------------------------------------------------------------------------------------------------------------------------------------------------------" \
                                    f"\n{product_price2[0][1]}\t\t\t\t    {self.Product_quantity_entry3.get()}\t\t\t\t{product_price2[0][3]}\t\t\t    {product_amount}")

                                self.billing_window.insert(tk.END, result_bill)

                                self.DB.adding_more_product_in_current_customer(self.customer_name_entry1.get(),
                                                                                self.customer_phone_entry2.get(),
                                                                                item_count,
                                                                                product_code_and_product_quantity,
                                                                                product_amount)
                            else:
                                messagebox.showinfo('QUANTITY EXCESS', 'Your product quantity is high from our store!')
                        except EXCEPTION as e:
                            print(e)
                            # messagebox.showerror("ERROR", "Please You first type in product details section then you press ADD PRODUCT button!")
                    else:
                        messagebox.showerror("PRODUCT CODE ERROR", "Please select right product code!")
                else:
                    messagebox.showerror("PHONE NO.", 'Please enter 10 digit mobile phone number!')
            else:
                messagebox.showerror("PHONE No.", "Please enter right mobile phone number.")
        else:
            messagebox.showerror("IDENTIFICATION ERROR", 'Please You first enter your personal credential!')

        self.billing_window.config(state=DISABLED)

        self.Product_quantity_entry3.delete(0, tk.END)
        self.Product_name_entry2.delete(0, tk.END)
        self.Product_code_entry1.delete(0, tk.END)

    # ============================Bill Generate=================================================================================
    def bill_generate(self):
        self.billing_window.config(state=NORMAL)
        customer_data = self.DB.last_current_customer(self.customer_name_entry1.get(), self.customer_phone_entry2.get())
        self.billing_window.delete('10.0', tk.END)

        for key, values in eval(customer_data[-1][5]).items():
            product_price0 = self.DB.for_result_database_call(key)
            product_amount0 = int(product_price0[3]) * int(values)

            quantity_update = int(product_price0[2]) - int(values)

            self.DB.update_quantity(quantity_update, key)

            billing_result0 = f"\n{product_price0[1]}\t\t\t\t    {values}\t\t\t\t{product_price0[3]}\t\t\t    {product_amount0}"

            self.billing_window.insert(tk.END, billing_result0)

        self.billing_result = f"\n================================================================================================" \
                              f"\n\t\t\t\t\t\t\t\t\tBILLING AMOUNT = {customer_data[-1][6]} ₹\n" \
                              f"++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++\n\t\t\t" \
                              f"Thank you for Shopping in Kanha Complex. Have a nice day!\n\t\t\t\tPlease Visit again!"
        self.billing_window.insert(tk.END, self.billing_result)
        # cur_inp = billing_window.get('1.0', 'end')
        # fl = open("bill.txt", "w+")
        # fl.write(cur_inp)
        # fl.close()
        confirmation_msg = messagebox.askyesno("Save Bill", "Do you want to save the bill?")
        if confirmation_msg > 0:
            self.bill_data = self.billing_window.get('1.0', END)
            f1 = open("bills/" + str('ab') + ".txt", "w", encoding="utf-8")
            f1.write(self.bill_data)
            f1.close()
            messagebox.showinfo("Saved", f"Bill no:{'ab'} Saved Successfully")
        else:
            return

        self.billing_window.config(state=DISABLED)


if __name__ == "__main__":
    BillSoftware = BillingWindow()