import re
import tkinter as tk
from tkinter import messagebox

login_window = tk.Tk()
login_window.geometry("900x600+350+90")
login_window.resizable(False, False)
login_window.title("Passaggio")

#! مسار نسبي عشان يشتغل على جهاز أي حد فينا
image_label = tk.PhotoImage(file="assets/passaggio.png")
lbl = tk.Label(login_window, image=image_label, bd=0)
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

#! 1 = Sign In , 2 = Create Account
mode = 1

#! دالة تنظيف الخانات عند التبديل بين الوضعين
def clear_fields():
    global n
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    entry_password.config(show="*")
    btn_show.config(text="show")
    n = 1

#! Switch to Sign In mode (2 fields: Email & Password)
def show_signin():
    global mode
    mode = 1
    clear_fields()

    btn_signin_toggle.config(bg="#18181B", fg="white", font=("Arial", 9, "bold"))
    btn_create_toggle.config(bg="#F4F4F5", fg="#18181B", font=("Arial", 9))
    lbl_welcome.config(text="Welcome back")
    lbl_subtitle.config(text="Sign in to manage your tickets")
    btn_submit.config(text="Sign In")

    #! Hide Full Name field
    lbl_name.place_forget()
    entry_name.place_forget()

    #! Restore original positions for Sign In
    lbl_email.place(x=55, y=282)
    entry_email.place(x=55, y=303, width=290, height=32)

    lbl_password.place(x=55, y=345)
    entry_password.place(x=55, y=366, width=245, height=32)
    btn_show.place(x=300, y=366, width=45, height=32)

    btn_submit.place(x=55, y=440, width=290, height=38)


#! Switch to Create Account mode (3 fields: Full Name, Email & Password)
def show_create():
    global mode
    mode = 2
    clear_fields()

    btn_create_toggle.config(bg="#18181B", fg="white", font=("Arial", 9, "bold"))
    btn_signin_toggle.config(bg="#F4F4F5", fg="#18181B", font=("Arial", 9))
    lbl_welcome.config(text="Create account")
    lbl_subtitle.config(text="Sign up to start booking tickets")
    btn_submit.config(text="Create Account")
  
    #! Show Full Name and shift Email & Password down cleanly
    lbl_name.place(x=55, y=276)
    entry_name.place(x=55, y=296, width=290, height=30)

    lbl_email.place(x=55, y=332)
    entry_email.place(x=55, y=352, width=290, height=30)

    lbl_password.place(x=55, y=388)
    entry_password.place(x=55, y=408, width=245, height=30)
    btn_show.place(x=300, y=408, width=45, height=30)

    btn_submit.place(x=55, y=446, width=290, height=36)


#! دالة الانتقال للصفحة الرئيسية
def open_home_page():
    #! هنا هنفتح شاشة الصفحة الرئيسية الأول قبل ما نقفل شاشة الدخول
    login_window.destroy()


#! دالة التأكد من صيغة الإيميل
def is_valid_email(email):
    return re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email) is not None


#! Submit button function
def submit():
    email = entry_email.get().strip()
    password = entry_password.get()

    if mode == 1:
        if email == "" or password == "":
            messagebox.showwarning("Warning", "Please enter your email and password.")
        elif not is_valid_email(email):
            messagebox.showwarning("Warning", "Please enter a valid email address.")
        else:
            #! هنا كود التأكد من الإيميل والباسورد في الداتابيز (SELECT)
            open_home_page()
    else:
        name = entry_name.get().strip()
        if name == "" or email == "" or password == "":
            messagebox.showwarning("Warning", "Please fill in all fields.")
        elif not is_valid_email(email):
            messagebox.showwarning("Warning", "Please enter a valid email address.")
        elif len(password) < 6:
            messagebox.showwarning("Warning", "Password must be at least 6 characters.")
        else:
            #! هنا كود إضافة المستخدم الجديد في الداتابيز (INSERT)
            messagebox.showinfo("Success", "Account created successfully!")
            open_home_page()


lbl_welcome = tk.Label(login_window, text="Welcome back", font=("Arial", 20, "bold"), bg="white", fg="#09090B")
lbl_welcome.place(x=55, y=165)

lbl_subtitle = tk.Label(login_window, text="Sign in to manage your tickets", font=("Arial", 9), bg="white", fg="#71717A")
lbl_subtitle.place(x=55, y=202)

btn_signin_toggle = tk.Button(login_window, text="Sign In", font=("Arial", 9, "bold"), bg="#18181B", fg="white", activebackground="#18181B", activeforeground="white", bd=0, cursor="hand2", command=show_signin)
btn_signin_toggle.place(x=55, y=235, width=145, height=34)

btn_create_toggle = tk.Button(login_window, text="Create Account", font=("Arial", 9), bg="#F4F4F5", fg="#18181B", activebackground="#E4E4E7", activeforeground="#18181B", bd=0, cursor="hand2", command=show_create)
btn_create_toggle.place(x=200, y=235, width=145, height=34)

#! Full Name widgets (created now, shown only in Create Account mode)
lbl_name = tk.Label(login_window, text="Full Name", font=("Arial", 9, "bold"), bg="white", fg="#18181B")
entry_name = tk.Entry(login_window, font=("Arial", 10), bg="white", fg="#18181B", relief="solid", bd=1, highlightthickness=1, highlightbackground="#E4E4E7", highlightcolor="#18181B")

lbl_email = tk.Label(login_window, text="Email", font=("Arial", 9, "bold"), bg="white", fg="#18181B")
lbl_email.place(x=55, y=282)

entry_email = tk.Entry(login_window, font=("Arial", 10), bg="white", fg="#18181B", relief="solid", bd=1, highlightthickness=1, highlightbackground="#E4E4E7", highlightcolor="#18181B")
entry_email.place(x=55, y=303, width=290, height=32)

lbl_password = tk.Label(login_window, text="Password", font=("Arial", 9, "bold"), bg="white", fg="#18181B")
lbl_password.place(x=55, y=345)

entry_password = tk.Entry(login_window, font=("Arial", 10), bg="white", fg="#18181B", relief="solid", bd=1, show="*", highlightthickness=1, highlightbackground="#E4E4E7", highlightcolor="#18181B")
entry_password.place(x=55, y=366, width=245, height=32)

#! create a button to show/hide password
btn_show = tk.Button(login_window, text="show", relief="flat", bd=0, bg="#18181B", fg="white", activebackground="#27272A", activeforeground="white", font=("Arial", 9, "bold"), cursor="hand2", command=click)
btn_show.place(x=300, y=366, width=45, height=32)

#! Submit button (Sign In or Create Account)
btn_submit = tk.Button(login_window, text="Sign In", font=("Arial", 10, "bold"), bg="#18181B", fg="white", activebackground="#27272A", activeforeground="white", bd=0, cursor="hand2", command=submit)
btn_submit.place(x=55, y=440, width=290, height=38)

login_window.mainloop()