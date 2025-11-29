from streamlit import *
from customtkinter import *
write("Welcome to task app")
if button("run"):
    scr = CTk()


    text_var = StringVar()

    CTkLabel(scr,text="welcome in to-do-list",font=("arial",20,"bold")).pack()
    CTkLabel(scr,text="Enter your tasks",font=("arial",20,"bold")).pack()
    text_input = CTkEntry(scr,textvariable=text_var,font=("arial",20,"bold"),width=300).pack()

    def create_task():
        task=text_var.get()
    


        a=CTkCheckBox(scr,text=task,font=("arial",20,"bold"))

        a.pack(pady=10)
        def delate_task():
            a.pack_forget()
            d.pack_forget()
        d=CTkButton(scr,text="remove",font=("arial",20,"bold"),fg_color=("#B10000"),command=delate_task)
        d.pack()


    CTkButton(scr,text="Add task",font=("arial",20,"bold"),fg_color=("#00A724"),command=create_task).pack()
    scr.mainloop()


