from tkinter import *

def button_clicked():
    print("Button clicked")
    new_text= input.get()
    my_label.config(text=new_text)



window = Tk()
window.title("My window")
window.minsize(500, 300)

# label
my_label = Label(text="My label" ,font=("Arial",24,"bold"))
my_label.config(text="New text ")
my_label.grid(row=0, column=0)

# button
button = Button(text="Click me",command=button_clicked)
button.grid(column=1, row=1)

# new button
new_button = Button(text="New Button",command=button_clicked)
new_button.grid(column=2, row=0)


# entry
input = Entry(width=10)
print(input.get())
input.grid(row=2, column=3  )



window.mainloop()
