from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import sqlite as sq

class student_info:
    def __init__(self,root):
        self.root = root
        root.resizable(0,0)
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width - 1120) // 2
        y = (screen_height - 600) // 2
        self.root.title("Student Information System")
        self.root.geometry(f"1120x600+{x}+{y}")

        font = ("calibri",25,"bold")
        font2= ("calibri",20,"bold","italic")
        font3 = ("calibri",15,"bold")
        font4 = ("calibri",20,"bold")
        font5 = ("calibri",14,"italic")   # output screen font

        header = Label(root,text = "Student Information System",font= font,fg="yellow",borderwidth=1,relief="solid",bg="red")
        header.pack(side = TOP,fill ="x")
        # frame input
        stu_input = Frame(root,bg = "white")
        stu_input.place(x=10,y=50,width=550,height=540)

        # FRAME OUTPUT
        stu_output = Frame(root,background = "#3C3D37",borderwidth=3)
        stu_output.place(x=570,y=50,width=540,height=540)
        
      
         

        stu_roll = Label(root,text = "Roll number",font = font2,fg="white",bg="#FF6600")
        stu_roll.place(x=50,y=100,width=200,height=50)

        self.txt_roll = Entry(root,font=font4,highlightbackground="black",highlightcolor="blue",highlightthickness=2)
        self.txt_roll.place(x=300,y=100,width=200,height=50)
        self.txt_roll.bind("<Return>", lambda event: self.txt_name.focus_set())  # Jump to Name entry on Return

        stu_name = Label(root,text = "Name",font = font2,fg="white",bg="#FF6600")
        stu_name.place(x=50,y=200,width=200,height=50)

        self.txt_name = Entry(root,font=font4,highlightbackground="black",highlightcolor="blue",highlightthickness=2)
        self.txt_name.place(x=300,y=200,width=200,height=50)
        self.txt_name.bind("<Return>", lambda event: self.txt_contact.focus_set())  # Jump to contact entry on Return

        stu_contact = Label(root,text = "Contact Number",font = font2,fg="white",bg="#FF6600")
        stu_contact.place(x=50,y=300,width=200,height=50)

        self.txt_contact = Entry(root,font=font4,highlightbackground="black",highlightcolor="blue",highlightthickness=2)
        self.txt_contact.place(x=300,y=300,width=200,height=50)
        self.txt_contact.bind("<Return>", lambda event: self.txt_roll.focus_set())  # Jump to roll entry on Return
 
        #BUTTONS
        #insert 
        btn1 = Button(root,text="Insert Record",fg="white",bg="#FF6600",font = font3,command=self.saverecord)
        btn1.place(x=20,y=420,width=120)
        # delete 
        btn2 = Button(root,text="Delete Record",fg="white",bg="#FF6600",font = font3,command=self.deleterecord)
        btn2.place(x=150,y=420,width=130)
        # edit
        btn3 = Button(root,text="Edit Record",fg="white",bg="#FF6600",font = font3,command=self.editrecord)
        btn3.place(x=290,y=420,width=120)
        # search
        btn4 = Button(root,text="Search Record",fg="white",bg="#FF6600",font = font3,command=self.searchrecord)
        btn4.place(x=420,y=420,width=130)
        # display all record
        btn5 = Button(root,text="Display Records",fg="white",bg="#FF6600",font = font3,command=self.displayrecord)
        btn5.place(x=20,y=480,width=140)
        # delete all record
        btn6 = Button(root,text="Delete all record",fg="white",bg="#FF6600",font = font3,command=self.delete_all_record)
        btn6.place(x=170,y=480,width=160)

    #FF6600
        self.tree = ttk.Treeview(stu_output,column=("roll","name","contact"),show='headings',height=20)
        self.tree.column('roll',anchor=CENTER,width=175)
        self.tree.heading("roll",text="Roll no")

        self.tree.column("name",anchor=CENTER,width=180)
        self.tree.heading("name",text="Student name")

        self.tree.column("contact",anchor=CENTER,width=180)
        self.tree.heading("contact",text="contact")
        #STYLE COLOR FORMAT
        self.style = ttk.Style(root)
        self.style.configure("Treeview",font=font5,background="white",fieldbackground="black",foreground = "black",rowheight=35)
        self.style.configure("Treeview.Heading",background="green",foreground = "black",font=font3)
        # self.style.theme_use("alt")  # Try using "default", "clam", or "alt"

        self.style.map("Treeview", 
               background=[("selected", "black")],  # Change selected row background
               foreground=[("selected", "lightgreen")])  # Change selected row text color
        self.fetch()
        self.tree.pack()
        
    def fetch(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        data = sq.getrecord()
        ind = 1
        for i in data:
            self.tree.insert("","end",text=ind,values=i)
            ind = ind + 1

    def saverecord(self):
        roll = self.txt_roll.get()
        name = self.txt_name.get()
        contact = self.txt_contact.get()
        sq.insert(roll,name,contact)  # CALL INSERT FUNCTION IN SQLITE FILE
        self.fetch()
        self.txt_roll.delete(0,END)
        self.txt_roll.insert(0,"")

        self.txt_name.delete(0,END)
        self.txt_name.insert(0,"")

        self.txt_contact.delete(0,END)
        self.txt_contact.insert(0,"")

    def searchrecord(self):
        roll = self.txt_roll.get()
        data = tuple(sq.search(roll))   # CALL SEARCH FUNCTION IN SQLITE FILE

        self.txt_name.delete(0,END) 
        self.txt_name.insert(0,"")
        
        self.txt_contact.delete(0,END)
        self.txt_contact.insert(0,"")
        
        # print(data[0][0])
        self.txt_name.insert(0,data[0][1])
        self.txt_contact.insert(0,data[0][2])  
        
    def deleterecord(self):
        if messagebox.askquestion("Warning","Are you really want to delete all Records") == "yes":
            roll = self.txt_roll.get()
            sq.delete(roll)   # CALL DELETE FUNCTION IN SQLITE FILE
            self.fetch()
        else: print("Record not deleted")    
    
    def editrecord(self):
        roll = self.txt_roll.get()
        name = self.txt_name.get()
        contact = self.txt_contact.get()
        sq.edit(name,contact,roll)   
        self.fetch()    # CALL EDIT FUNCTION IN SQLITE FILE
        self.txt_roll.delete(0,END)
        self.txt_roll.insert(0,"")
        self.txt_name.delete(0,END)
        self.txt_name.insert(0,"")
        self.txt_contact.delete(0,END)
        self.txt_contact.insert(0,"")  

    def displayrecord(self):
        data = sq.getrecord()     # CALL GETRECORD FUNCTION IN SQLITE FILE
        for row in data:
            print(tuple(row))

    def delete_all_record(self):
        if messagebox.askquestion("Warning","Are you really want to delete all Records") == "yes" :
            sq.all_delete()     # CALL ALL_DELETE FUNCTION IN SQLITE FILE
            self.fetch()

    

root  = Tk()    
stu = student_info(root)   
root.mainloop()