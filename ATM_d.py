from tkinter import *
from tkinter import ttk
import tkinter.messagebox


class ATM:

    def __init__(self, root):
        self.root = root
        blank_space = " "
        self.root.title(110 * blank_space + "ATM System")
        self.root.geometry("850x760+280+0")
        self.root.configure(bg='gainsboro')
        # =====================================FRAMES====================================================================

        MainFrame = Frame(self.root, bd=20, width=780, height=700, relief=RIDGE)
        MainFrame.grid()

        TopFrame1 = Frame(MainFrame, bd=7, width=785, height=300, relief=RIDGE)
        TopFrame1.grid(row=1, column=0, padx=12)

        TopFrame2 = Frame(MainFrame, bd=7, width=770, height=300, relief=RIDGE)
        TopFrame2.grid(row=0, column=0, padx=8)

        TopFrame2Left = Frame(TopFrame2, bd=5, width=190, height=300, relief=RIDGE)
        TopFrame2Left.grid(row=0, column=0, padx=4)

        TopFrame2Mid = Frame(TopFrame2, bd=5, width=200, height=300, relief=RIDGE)
        TopFrame2Mid.grid(row=0, column=1, padx=4)

        TopFrame2Right = Frame(TopFrame2, bd=5, width=190, height=300, relief=RIDGE)
        TopFrame2Right.grid(row=0, column=2, padx=4)

        # ===========================================FUNCTION================================================================

        def enter_pin():
            pinNo = self.txtReceipt.get('1.0', 'end-1c')
            if ((pinNo == '2213') or (pinNo == str('4323')) or (pinNo == str('5982'))):
                self.txtReceipt.delete('1.0', END)

                self.txtReceipt.insert(END, '\t\t ATM' + "\n\n")
                self.txtReceipt.insert(END, 'Cash Withdrawal \t\t\t\tLoan' + '\n\n\n\n')
                self.txtReceipt.insert(END, 'Cash With Receipt \t\t\t\tDeposit' + '\n\n\n\n')
                self.txtReceipt.insert(END, 'Balance Check \t\t\t       Request New Pin' + '\n\n\n\n\n')
                self.txtReceipt.insert(END, 'Mini Statement \t\t\t         Print Statement')

                self.bttn_arrow_left1 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                               command=withdrawalcash,
                                               state=NORMAL, bg='light gray').grid(row=0, column=0, padx=4, pady=4)

                self.bttn_arrow_left2 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                               state=NORMAL, bg='light gray').grid(row=1, column=0, padx=2, pady=4)

                self.bttn_arrow_left3 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                               command=balance,
                                               state=NORMAL, bg='light gray').grid(row=2, column=0, padx=2, pady=4)

                self.bttn_arrow_left4 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                               command=statement,
                                               state=NORMAL, bg='light gray').grid(row=3, column=0, padx=2, pady=4)

                # =================================RIGHT===============================================

                self.bttn_arrow_right1 = Button(TopFrame2Right, text='<<', width=10, height=1,
                                                font=('arial', 22, 'bold'), command=loan,
                                                state=NORMAL, bg='light gray').grid(row=0, column=2, padx=4, pady=4)

                self.bttn_arrow_right2 = Button(TopFrame2Right, text='<<', width=10, height=1,
                                                font=('arial', 22, 'bold'), command=deposit,
                                                state=NORMAL, bg='light gray').grid(row=1, column=2, padx=2, pady=4)

                self.bttn_arrow_right3 = Button(TopFrame2Right, text='<<', width=10, height=1,
                                                font=('arial', 22, 'bold'), command=request_new_pin,
                                                state=NORMAL, bg='light gray').grid(row=2, column=2, padx=2, pady=4)

                self.bttn_arrow_right4 = Button(TopFrame2Right, text='<<', width=10, height=1,
                                                font=('arial', 22, 'bold'), command=statement,
                                                state=NORMAL, bg='light gray').grid(row=3, column=2, padx=2, pady=4)
            else:
                self.txtReceipt.delete('1.0', END)

                self.txtReceipt.insert(END, 'Invalid Pin!' + "\n\n")

        def clear():
            self.txtReceipt.delete('1.0', END)

            self.bttn_arrow_left1 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                           state=DISABLED, bg='light gray').grid(row=0, column=0, padx=4, pady=4)

            self.bttn_arrow_left2 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                           state=DISABLED, bg='light gray').grid(row=1, column=0, padx=2, pady=4)

            self.bttn_arrow_left3 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                           state=DISABLED, bg='light gray').grid(row=2, column=0, padx=2, pady=4)

            self.bttn_arrow_left4 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                           state=DISABLED, bg='light gray').grid(row=3, column=0, padx=2, pady=4)

            # =================================RIGHT===============================================

            self.bttn_arrow_right1 = Button(TopFrame2Right, text='<<', width=10, height=1,
                                            font=('arial', 22, 'bold'),
                                            state=DISABLED, bg='light gray').grid(row=0, column=2, padx=4, pady=4)

            self.bttn_arrow_right2 = Button(TopFrame2Right, text='<<', width=10, height=1,
                                            font=('arial', 22, 'bold'),
                                            state=DISABLED, bg='light gray').grid(row=1, column=2, padx=2, pady=4)

            self.bttn_arrow_right3 = Button(TopFrame2Right, text='<<', width=10, height=1,
                                            font=('arial', 22, 'bold'),
                                            state=DISABLED, bg='light gray').grid(row=2, column=2, padx=2, pady=4)

            self.bttn_arrow_right4 = Button(TopFrame2Right, text='<<', width=10, height=1,
                                            font=('arial', 22, 'bold'),
                                            state=DISABLED, bg='light gray').grid(row=3, column=2, padx=2, pady=4)

        def insert0():
            value_0 = 0
            self.txtReceipt.insert(END, value_0)

        def insert1():
            value_1 = 1
            self.txtReceipt.insert(END, value_1)

        def insert2():
            value_2 = 2
            self.txtReceipt.insert(END, value_2)

        def insert3():
            value_3 = 3
            self.txtReceipt.insert(END, value_3)

        def insert4():
            value_4 = 4
            self.txtReceipt.insert(END, value_4)

        def insert5():
            value_5 = 5
            self.txtReceipt.insert(END, value_5)

        def insert6():
            value_6 = 6
            self.txtReceipt.insert(END, value_6)

        def insert7():
            value_7 = 7
            self.txtReceipt.insert(END, value_7)

        def insert8():
            value_8 = 8
            self.txtReceipt.insert(END, value_8)

        def insert9():
            value_9 = 9
            self.txtReceipt.insert(END, value_9)

        def cancel():
            Cancel = tkinter.messagebox.askyesno("ATM", "Confirm, You want to cancel!")
            if Cancel > 0:
                self.root.destroy()

        def withdrawalcash():
            enter_pin()
            self.txtReceipt.delete('1.0', END)
            self.txtReceipt.focus_set()

        def loan():
            enter_pin()
            self.txtReceipt.delete('1.0', END)
            self.txtReceipt.insert(END, 'Loan $ ')
            self.txtReceipt.focus_set()

        def deposit():
            enter_pin()
            self.txtReceipt.delete('1.0', END)
            self.txtReceipt.insert(END, '\t WELCOME in AXIS Bank!\n\n\n')
            self.txtReceipt.insert(END, 'Deposit $ ')
            self.txtReceipt.focus_set()

        def request_new_pin():
            enter_pin()
            self.txtReceipt.delete('1.0', END)
            self.txtReceipt.insert(END, '\t WELCOME in AXIS Bank!\n\n\n')
            self.txtReceipt.insert(END, ' NEW PIN : \n\n')
            self.txtReceipt.insert(END, ' CONFIRM NEW PIN : \n\n')
            self.txtReceipt.insert(END, 'Cash Withdrawal \t\t\t\tLoan' + '\n\n\n\n')
            self.txtReceipt.insert(END, 'Cash With Receipt \t\t\t\tDeposit' + '\n\n\n\n')
            self.txtReceipt.insert(END, 'Balance Check \t\t\t       Request New Pin' + '\n\n\n\n')
            self.txtReceipt.insert(END, 'Mini Statement \t\t\t         Print Statement')
            self.txtReceipt.insert(END, '\t\t\tThanks for using AXIS Bank!')

        def balance():
            self.txtReceipt.delete('1.0', END)
            self.txtReceipt.insert(END, '\t WELCOME in AXIS Bank!\n\n')
            self.txtReceipt.insert(END, '$ 1256 \n')
            self.txtReceipt.insert(END, 'Cash Withdrawal \t\t\t\tLoan' + '\n\n\n\n')
            self.txtReceipt.insert(END, 'Cash With Receipt \t\t\t\tDeposit' + '\n\n\n\n')
            self.txtReceipt.insert(END, 'Balance Check \t\t\t       Request New Pin' + '\n\n\n\n')
            self.txtReceipt.insert(END, 'Mini Statement \t\t\t         Print Statement')
            self.txtReceipt.insert(END, '\t\t\tThanks for using AXIS Bank!')

        def statement():
            pinNo1 = str(self.txtReceipt.get("1.0", "end-1c"))
            pinNo2 = str(pinNo1)
            pinNo3 = float(pinNo2)
            pinNo4 = float(1256 - pinNo3)
            self.txtReceipt.delete('1.0', END)
            self.txtReceipt.insert(END, '\t' + str(pinNo4) + '\n\n')
            self.txtReceipt.insert(END, '\t\t\t\n\n Account Balance : $' + str(pinNo4) + '\t\t\n\n')
            self.txtReceipt.insert(END, 'Rent \t\t\t\t $ 1200 \n\n')
            self.txtReceipt.insert(END, 'Student Loan \t\t\t\t $120 \n\n')
            self.txtReceipt.insert(END, 'Rent \t\t\t\t $ 1200 \n\n')
            self.txtReceipt.insert(END, "Sainsbury's \t\t\t\t $69.72 \n\n")
            self.txtReceipt.insert(END, 'Pounland \t\t\t\t $ 19')

        # ====================================WIDGET=========================================================================

        self.txtReceipt = Text(TopFrame2Mid, height=17, width=42, bd=12, font=('arial', 9, 'bold'))
        self.txtReceipt.grid(row=0, column=0)

        # ===================================LEFT======================================

        self.bttn_arrow_left1 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                       command=withdrawalcash,
                                       state=DISABLED, bg='light gray').grid(row=0, column=0, padx=4, pady=4)

        self.bttn_arrow_left2 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                       state=DISABLED, bg='light gray').grid(row=1, column=0, padx=2, pady=4)

        self.bttn_arrow_left3 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                       command=balance,
                                       state=DISABLED, bg='light gray').grid(row=2, column=0, padx=2, pady=4)

        self.bttn_arrow_left4 = Button(TopFrame2Left, text='>>', width=10, height=1, font=('arial', 22, 'bold'),
                                       command=statement,
                                       state=DISABLED, bg='light gray').grid(row=3, column=0, padx=2, pady=4)

        # =================================RIGHT===============================================

        self.bttn_arrow_right1 = Button(TopFrame2Right, text='<<', width=10, height=1, font=('arial', 22, 'bold'),
                                        command=loan,
                                        state=DISABLED, bg='light gray').grid(row=0, column=2, padx=4, pady=4)

        self.bttn_arrow_right2 = Button(TopFrame2Right, text='<<', width=10, height=1, font=('arial', 22, 'bold'),
                                        command=deposit,
                                        state=DISABLED, bg='light gray').grid(row=1, column=2, padx=2, pady=4)

        self.bttn_arrow_right3 = Button(TopFrame2Right, text='<<', width=10, height=1, font=('arial', 22, 'bold'),
                                        command=request_new_pin,
                                        state=DISABLED, bg='light gray').grid(row=2, column=2, padx=2, pady=4)

        self.bttn_arrow_right4 = Button(TopFrame2Right, text='<<', width=10, height=1, font=('arial', 22, 'bold'),
                                        command=statement,
                                        state=DISABLED, bg='light gray').grid(row=3, column=2, padx=2, pady=4)

        # ============================PIN NUMBER BUTTON================================================
        """             
        # self.img1 = PhotoImage(file='image/one.png')
        # self.btn1 = Button(TopFrame1, width=160, height=60, state=DISABLED, image=self.img1).grid(row=1, column=0, padx=2, pady=4)
        """

        self.btn1 = Button(TopFrame1, width=11, height=1, text='1', font=('airial', 20, 'bold'), bg='light gray',
                           command=insert1).grid(
            row=4, column=0, padx=4, pady=4)

        self.btn2 = Button(TopFrame1, width=11, height=1, text='2', font=('airial', 20, 'bold'), bg='light gray',
                           command=insert2).grid(
            row=4, column=1, padx=2, pady=4)

        self.btn3 = Button(TopFrame1, width=10, height=1, text='3', font=('airial', 20, 'bold'), bg='light gray',
                           command=insert3).grid(
            row=4, column=2, padx=2, pady=4)

        self.btn_cancel = Button(TopFrame1, width=10, height=1, text='CANCEL', font=('airial', 20, 'bold'), bg='red',
                                 command=cancel).grid(
            row=4, column=3, padx=2, pady=4)

        # ========================================

        self.btn4 = Button(TopFrame1, width=11, height=1, text='4', font=('airial', 20, 'bold'), bg='light gray',
                           command=insert4).grid(
            row=3, column=0, padx=2, pady=4)

        self.btn5 = Button(TopFrame1, width=11, height=1, text='5', font=('airial', 20, 'bold'), bg='light gray',
                           command=insert5).grid(
            row=3, column=1, padx=2, pady=4)

        self.btn6 = Button(TopFrame1, width=10, height=1, text='6', font=('airial', 20, 'bold'), bg='light gray',
                           command=insert6).grid(
            row=3, column=2, padx=2, pady=4)

        self.btn_enter = Button(TopFrame1, width=10, height=1, text='ENTER', font=('airial', 20, 'bold'), bg='green',
                                command=enter_pin).grid(row=3, column=3, padx=2, pady=4)

        # =======================================

        self.btn7 = Button(TopFrame1, width=11, height=1, text='7', font=('airial', 20, 'bold'), bg='light gray',
                           command=insert7).grid(
            row=2, column=0, padx=2, pady=4)

        self.btn8 = Button(TopFrame1, width=11, height=1, text='8', font=('airial', 20, 'bold'), bg='light gray',
                           command=insert8).grid(
            row=2, column=1, padx=2, pady=4)

        self.btn9 = Button(TopFrame1, width=10, height=1, text='9', font=('airial', 20, 'bold'), bg='light gray',
                           command=insert9).grid(
            row=2, column=2, padx=2, pady=4)

        self.btn_clear = Button(TopFrame1, width=10, height=1, text='CLEAR', font=('airial', 20, 'bold'), bg='yellow',
                                command=clear).grid(
            row=2, column=3, padx=2, pady=4)

        # ==================================================

        self.btn0 = Button(TopFrame1, width=11, height=1, text=' ', font=('airial', 20, 'bold'), bg='light gray').grid(
            row=1, column=0, padx=2, pady=4)

        self.btn0 = Button(TopFrame1, width=11, height=1, text='0', font=('airial', 20, 'bold'), bg='light gray',
                           command=insert0).grid(
            row=1, column=1, padx=2, pady=4)

        self.btn0 = Button(TopFrame1, width=10, height=1, text=' ', font=('airial', 20, 'bold'), bg='light gray').grid(
            row=1, column=2, padx=2, pady=4)

        self.btn0 = Button(TopFrame1, width=10, height=1, text=' ', font=('airial', 20, 'bold'), bg='light gray').grid(
            row=1, column=3, padx=2, pady=4)


if __name__ == '__main__':
    root = Tk()
    application = ATM(root)
    root.mainloop()