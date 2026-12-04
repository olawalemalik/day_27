from tkinter import *

def button_clicked():
    print("Button clicked")
    new_text = round(float(miles_input.get()) * 1.60934)
    answer.config(text=new_text)



window = Tk()
window.title("Miles to Km Converter")
window.minsize(400, 200)



# entry
miles_input = Entry(width=10)
print(miles_input.get())
miles_input.grid(row=0, column=1)


# label 1
miles = Label(text="Miles" )
miles.grid(row=0, column=2)

#label_2
equal_to = Label(text=" is equal to")
equal_to.grid(row=1, column=0)

# label 3
answer = Label(text="0")
answer.grid(row=1, column=1)
answer.config(padx= 10,pady=10)

# label 4
km = Label(text="Km")
km.grid(row=1, column=2)
km.config(padx= 10,pady=10)



# button
button = Button(text="Calculate",command=button_clicked)
button.grid(row=2, column=1)




window.mainloop()
