import math
import tkinter as tk
from tkinter import *
from tkinter import ttk



class FoodRestaurant:

    def __init__(self):
        root.title("FOOD RESTAURANT")
        root.maxsize(1200, 600)
        root.minsize(1200, 600)

        # lucid = tkFont.Font(family='Lucida Calligraphy font', size=20, weight='bold')
        self.var_combo_food_search = StringVar()
        self.var_combo_quantity_search = StringVar()
        self.price_of_food_label = StringVar()


        banner_frame = LabelFrame(root, bg='#f6feff', relief=RIDGE)
        banner_frame.place(x=0, y=0, relwidth=1)

        main_label = Label(banner_frame, text="FOOD RESTAURANT", font=('arial', 30, 'bold'), bg='#f6feff')
        main_label.grid(row=0, column=0, padx=400, pady=5)

        # credential_frame = LabelFrame(root)
        # credential_frame.place(x=0, y=70)

        food_item = Label(root, text="Food item: ", font=('lucid', 12, 'bold'))
        food_item.place(x=400, y=125)

        select_your_food = ttk.Combobox(root, textvariable=self.var_combo_food_search, state='readonly', font=('arial', 12, 'bold'), width=21)
        select_your_food['value'] = ('water', 'Veg Pizza', 'Veg Burger', 'Paneer', 'Edli Dosa', 'snacks', 'Cold-drinks', 'Maggie',
                                     'Pasta', 'Noodles', 'Paratha', 'Salade', 'Chapati', 'Momo', 'Coffee', 'Green Tea', 'Harble Tea',
                                     'Kheer', 'Sabudana', 'Sawaiy', 'Halwa', 'Puri', 'Litti', 'Khichdi', 'Samosa', 'Sweets', 'Fruits')
        # select_your_food.current(0)
        select_your_food.place(x=540, y=125)

        no_of_Quantity = Label(root, text="Quantity", font=('lucid', 12, 'bold'))
        no_of_Quantity.place(x=400, y=175)

        select_your_quantity = ttk.Combobox(root, textvariable=self.var_combo_quantity_search, state='readonly', font=('arial', 12, 'bold'), width=21)
        select_your_quantity['value'] = (1,2,3,4,5,6,7,8,9,10)
        select_your_quantity.current(0)
        select_your_quantity.place(x=540, y=175)

        price_of_food_label = Label(root, text="Price", font=('lucid', 12, 'bold'))
        price_of_food_label.place(x=400, y=225)

        price_of_food_input = Entry(root, textvariable=self.price_of_food_label, font=('arial', 12, 'bold'), width=23)
        price_of_food_input.place(x=540, y=225)


        gst_price_calcultor = Button(root, text="Total with 5% G.S.T.", font=("italic", 12, 'bold'), fg='cadet blue',
                                     command=self.total_price)
        gst_price_calcultor.place(x=450, y=300)


    def total_price(self):
            total_price = int(self.var_combo_quantity_search.get()) * int(self.price_of_food_label.get())
            total_price += math.ceil(((total_price)*5)/100)

            price_ouptut = Label(root, text=('Please Pay:  '+str(total_price)+'$'), font=('arial', 14, 'bold'), bg='#f6feff', padx=50, pady=5)
            price_ouptut.place(x=408, y=340)


if __name__ == '__main__':

    root = tk.Tk()
    FoodRestaurant()
    root.mainloop()