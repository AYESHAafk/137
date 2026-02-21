from tkinter import *

from tkinter import messagebox

from PIL import Image, ImageTk

# Setting up Main Window

root = Tk()

root.title('Denomination Counter')

root.configure(bg='light blue')

root.geometry('650x400')

# Adding Image and Labels in the Main Window

upload = Image.open("flowers.jpeg")

# Resize the image using resize() method

upload = upload.resize((300, 300))

image = ImageTk.PhotoImage(upload)

label = Label(root, image=image, bg='light blue')

label.place(x=180, y=20)

label1 = Label(root,text="Hey User! Welcome to Denomination Counter Application.",bg='light blue')

label1.place(relx=0.5, y=340, anchor=CENTER)

# Function to display a messagebox and proceed if OK is clicked

def msg():

 MsgBox = messagebox.showinfo("Alert", "Do you want to calculate the denomination count?")
 if MsgBox == 'ok':

   topwin()

# Adding Buttons to the main window

button1 = Button(root,text="Let's get started!",command=msg,bg='brown', fg='white')

button1.place(x=260, y=360)

def topwin():
  top=Toplevel()
  top.title("domination calculator")
  top.configure(bg="#D59D84")
  top.geometry("600x350")

  lbl=Label(top,text="Enter total amount",bg="#C8A4A448",fg="#FFFFFF")
  entry=Entry(top)
  labl=Label(top,text="Here are the number of notes for each domination",bg="#C8A4A448",fg="#FFFFFF")

  l1=Label(top,text="2000",bg="light gray") 
  l2=Label(top,text="500",bg="light gray") 
  l3=Label(top,text="100",bg="light gray") 

  entry1=Entry(top)
  entry2=Entry(top)
  entry3=Entry(top)
  def calculator():
    try:
      global amount
      amount=int(entry.get())
      note2000=amount // 2000
      amount %= 2000
      note500=amount // 500
      amount %= 500
      note100=amount // 100

      entry1.delete(0,END)
      entry2.delete(0,END)
      entry3.delete(0,END)

      entry1.insert(END,str(note2000))
      entry2.insert(END,str(note500))
      entry3.insert(END,str(note100))
    except ValueError:
      messagebox.showerror("Error!", "Please enter a valid value.")  

    btn=Button(top, text="calculate",command=calculator,bg="Brown",fg="#FFFFFF")  
    lbl.place(x=230, y=50 )

    entry.place(x=200, y=80 )

    btn.place(x=240, y=120 )

    labl.place(x=140, y=170 )

    l1.place(x=180, y=200 )

    l2.place(x=180, y=230 )

    l3.place(x=180, y=260 )

    entry1.place(x=270, y=200 )

    entry2.place(x=270, y=230 )

    entry3.place(x=270, y=260)

    top.mainloop()
root.mainloop()    



