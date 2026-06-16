from tkinter import *

def calculate():
    answer = eval(box.get())
    box.delete(0, END)
    box.insert(0, answer)

root = Tk()
root.title("Calculator")
root.geometry("400x300")

frame = Frame(root)
frame.place(relx=0.5, rely=0.5, anchor="center")

Label(frame,
      text="Simple Calculator",
      font=("Arial", 14, "bold")).pack(pady=10)

box = Entry(frame,
            width=20,
            font=("Arial", 12, "bold"))
box.pack(pady=10)

Button(frame,
       text="Calculate",
       font=("Arial", 12, "bold"),
       command=calculate).pack()

root.mainloop()
