from tkinter import *
from tkinter.colorchooser import askcolor

class Paint():
    def __init__(self):
        self.gui = Tk()
        self.gui.config(background="white")
        self.gui.title("Whiteboard")
        self.gui.geometry("700x700")
        self.pen = Button(self.gui, text="Pen", width=6, bg="lightblue", fg="navy", font=("Arial", 12, "bold"),command = self.Draw)
        self.pen.place(x=50, y=20)
        self.brush = Button(self.gui, text="Brush", width=6, bg="lightblue", fg="navy", font=("Arial", 12, "bold"),command = self.Paint)
        self.brush.place(x=150, y=20)
        self.eraser = Button(self.gui, text="Eraser", width=6, bg="lightblue", fg="navy", font=("Arial", 12, "bold"),command = self.Erase)
        self.eraser.place(x=250, y=20)
        self.color = Button(self.gui, text="Color", width=6, bg="lightblue", fg="navy", font=("Arial", 12, "bold"),command = self.Select_Color)
        self.color.place(x=350, y=20)
        self.clear = Button(self.gui, text="Clear", width=6, bg="lightblue", fg="navy", font=("Arial", 12, "bold"),command = self.ClearAll)
        self.clear.place(x=450, y=20)
        self.size=Scale(self.gui,from_=1, to=10, orient = HORIZONTAL)
        self.size.place(x=550, y=20)     
        self.canvas=Canvas(self.gui,bg = "white", width = 620, height = 620)
        self.canvas.place(x=40, y=60)     
        self.Set_Up()

        self.gui.mainloop()

    def Set_Up(self):
        self.old_x = None
        self.old_y = None
        self.cr = "black"
        self.eraser_on=False
        self.active_button = self.pen
    
    def Select_Color(self):
        self.cr = askcolor(color = self.cr)[1]

    def Draw(self):
        self.activate(self.pen)
    
    def Paint(self):
        self.activate(self.brush)

    def Erase(self):
        self.activate(self.eraser,eraser_mode = True)
    
    def ClearAll(self):
        self.activate(self.clear)
        self.canvas.delete('all')

Paint()