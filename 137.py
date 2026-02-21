from tkinter import *
window = Tk()
window.title("main")
window.geometry("600x600")
window.configure(bg="#FFFFFF")

def topwin():
   
   windo = Toplevel()
   windo.title("topwin")
   windo.geometry("600x600")
   windo.configure(bg="#FFFFFF")
   label=Label(windo ,text="this is the top window.",bg="#111111",fg="#FFFFFF")
   label.pack()
   windo.mainloop()

la=Label(text="this the main window")
bt=Button(text="click to open the top window", command=topwin,bg="#111111",fg="#FFFFFF")
la.pack()
bt.pack()

window.mainloop()