from tkinter import *
from tkinter import PhotoImage

root = Tk()
root.title("TimeControlFutures")
root.geometry('640x480')

class SubjectBlock:
    def __init__(self, name, column, row1, row2, image):
        self.subject_name = name
        self.column = column
        self.text_row = row1
        self.image_row = row2
        self.image = image

    def show_element(self):
        font_size = 25
        pad_x, pad_y = 10, 5
        btn = Button(root, text = 'START', font=('Bahnschrift',font_size,'bold'), fg='white', width=9, background='black')
        btn.grid(row=self.text_row ,column=self.column, padx=pad_x, pady=pad_y)

        img_lable = Label(root, image=self.image)
        img_lable.grid(row=self.image_row, column=self.column, padx=pad_x, pady=pad_y)

        timer = Label(root, text='')

Math = SubjectBlock('Math', 0, 1, 0, PhotoImage(file="images/math.png"))
Rus = SubjectBlock('Rus', 1, 1, 0,PhotoImage(file="images/rus.png"))
Inf = SubjectBlock('Inf', 2, 1, 0,PhotoImage(file="images/inf.png"))

Math.show_element()
Rus.show_element()
Inf.show_element()

root.mainloop()