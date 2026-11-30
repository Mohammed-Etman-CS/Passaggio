from tkinter import *

login_window = Tk()
login_window.geometry("900x600+350+90")
login_window.minsize(400, 300)
login_window.resizable(False, False)
login_window.title("TixFlow Login")

image_label = PhotoImage(file=r"D:\Project Team\tixflow_backdrop.png")
lbl = Label(login_window, image=image_label, borderwidth=0)
lbl.place(x=0, y=0)

#! create a function to show/hide password
n = 1
def click():
    global n
    if n == 1:
        entry_password.config(show="")
        btn_show.config(text="hide")
        n = 2
    else:
        entry_password.config(show="*")
        btn_show.config(text="show")
        n = 1

def show_signin():
    btn_signin_toggle.config(bg="#18181B", fg="white", font=("Arial", 9, "bold"))
    btn_create_toggle.config(bg="#F4F4F5", fg="#18181B", font=("Arial", 9))
    lbl_welcome.config(text="Welcome back")
    lbl_subtitle.config(text="Sign in to manage your tickets")
    btn_submit.config(text="Sign In")

def show_create():
    btn_create_toggle.config(bg="#18181B", fg="white", font=("Arial", 9, "bold"))
    btn_signin_toggle.config(bg="#F4F4F5", fg="#18181B", font=("Arial", 9))
    lbl_welcome.config(text="Create account")
    lbl_subtitle.config(text="Sign up to start booking tickets")
    btn_submit.config(text="Create Account")

lbl_welcome = Label(login_window, text="Welcome back", font=("Arial", 20, "bold"), bg="white", fg="#09090B")
lbl_welcome.place(x=55, y=165)

lbl_subtitle = Label(login_window, text="Sign in to manage your tickets", font=("Arial", 9), bg="white", fg="#71717A")
lbl_subtitle.place(x=55, y=202)

btn_signin_toggle = Button(login_window, text="Sign In", font=("Arial", 9, "bold"), bg="#18181B", fg="white", activebackground="#18181B", activeforeground="white", bd=0, cursor="hand2", command=show_signin)
btn_signin_toggle.place(x=55, y=235, width=145, height=34)

btn_create_toggle = Button(login_window, text="Create Account", font=("Arial", 9), bg="#F4F4F5", fg="#18181B", activebackground="#E4E4E7", activeforeground="#18181B", bd=0, cursor="hand2", command=show_create)
btn_create_toggle.place(x=200, y=235, width=145, height=34)

lbl_email = Label(login_window, text="Email", font=("Arial", 9, "bold"), bg="white", fg="#18181B")
lbl_email.place(x=55, y=282)

entry_email = Entry(login_window, font=("Arial", 10), bg="white", fg="#18181B", relief="solid", bd=1,highlightthickness=1, highlightbackground="#E4E4E7", highlightcolor="#18181B")
entry_email.place(x=55, y=303, width=290, height=32)

lbl_password = Label(login_window, text="Password", font=("Arial", 9, "bold"), bg="white", fg="#18181B")
lbl_password.place(x=55, y=345)

entry_password = Entry(login_window, font=("Arial", 10), bg="white", fg="#18181B", relief="solid", bd=1, show="*", highlightthickness=1, highlightbackground="#E4E4E7", highlightcolor="#18181B")
entry_password.place(x=55, y=366, width=245, height=32)

#! create a button to show/hide password
btn_show = Button(login_window, text="show", relief="flat", bd=0, bg="#18181B", fg="white", activebackground="#27272A", activeforeground="white", font=("Arial", 9, "bold"), cursor="hand2", command=click)
btn_show.place(x=300, y=366, width=45, height=32)

#! Create a checkbutton for "Remember me"
remember_var = IntVar()
chk_remember = Checkbutton(login_window, text="Remember me", variable=remember_var, font=("Arial", 9), bg="white", fg="#52525B", activebackground="white")
chk_remember.place(x=52, y=406)

lbl_forgot = Label(login_window, text="Forgot password?", font=("Arial", 9), bg="white", fg="#18181B", cursor="hand2")
lbl_forgot.place(x=243, y=408)

btn_submit = Button(login_window, text="Sign In", font=("Arial", 10, "bold"), bg="#18181B", fg="white", activebackground="#27272A", activeforeground="white", bd=0, cursor="hand2")
btn_submit.place(x=55, y=440, width=290, height=38)

lbl_or = Label(login_window, text="or sign in with", font=("Arial", 8), bg="white", fg="#71717A")
lbl_or.place(x=163, y=490)

btn_google = Button(login_window, text="Google", font=("Arial", 9, "bold"), bg="white", fg="#18181B", relief="solid", bd=1, cursor="hand2")
btn_google.place(x=55, y=515, width=140, height=34)

btn_github = Button(login_window, text="GitHub", font=("Arial", 9, "bold"), bg="white", fg="#18181B", relief="solid", bd=1, cursor="hand2")
btn_github.place(x=205, y=515, width=140, height=34)

login_window.mainloop()