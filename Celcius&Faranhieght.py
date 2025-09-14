from tkinter import *
window = Tk()
window.geometry("2000x2000")
window.title ("C&F")
window.config(background = "pink")
def show_temperature ():
    try: 
        CF = int(FC.get())
        error_msg.place_forget()
    except:
        error_msg.place(x= 520, y=500)
    calculation= (CF*1.8)+32
    title.config(text ="Temprature in Farenheit " + str (calculation))
title = Label(window, text = "From Celcius to Faranhieght", bg = "LightCyan2", fg= "black")
title.place (x=500, y=50 )
title2 = Label(window, text = "Enter tempeature and celcius", bg = "LightCyan2", fg= "black")
title2.place (x=300, y=100 )
FC = Entry()
FC.place(x=700, y=100)
title = Label(window,text = "Temprature in Farenheit",bg = "LightCyan2", fg= "black" )
title.place(x=510, y=200)
error_msg = Label(window, text= "Error please enter valid imput", bg = "LightCyan2", fg= "red")
submit = Button(window,text="submit", bg = "LightCyan2", fg= "black", command = show_temperature)
submit.place (x=560, y=100)
window.mainloop()