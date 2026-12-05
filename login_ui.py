import tkinter as tk
from tkinter import messagebox
from main import open_main_window

login_window = tk.Tk()
login_window.geometry("900x600+250+80")

login_window.minsize(800, 500)
login_window.title("Passaggio")

#! النص الشمال: فريم أبيض شايل الفورم وواخد 45% من عرض الشاشة
left_frame = tk.Frame(login_window, bg="white")
left_frame.place(relx=0, rely=0, relwidth=0.45, relheight=1)

#! النص اليمين: فريم باللون البني واخد باقي العرض (55% من الشاشة)
right_frame = tk.Frame(login_window, bg="#2E1E16")
right_frame.place(relx=0.45, rely=0, relwidth=0.55, relheight=1)

#! نص الخلفية الكريمي في اليمين عشان يكمل لون التذكرة لما الشاشة تكبر
right_cream_half = tk.Frame(right_frame, bg="#E5DED6")
right_cream_half.place(relx=0.5, x=-18, rely=0, relwidth=0.5, width=18, relheight=1)

#! تحميل صورة التذكرة وعرضها في منتصف الجزء اليمين بالظبط
right_img = tk.PhotoImage(file="assets/right_bg.png")
lbl_right_img = tk.Label(right_frame, image=right_img, bg="#2E1E16", bd=0)
lbl_right_img.place(relx=0.5, rely=0.5, anchor="center")

#! فريم داخلي متسنتر في النص الشمال شايل الخانات والأزرار وبيتمدد مع الشاشة
form_frame = tk.Frame(left_frame, bg="white")
form_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.82, relheight=0.86)

#! متغير ودالة لإظهار وإخفاء الباسورد عند الضغط على زرار show / hide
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

#! متغير يحدد الوضع الحالي: 1 = تسجيل دخول (Sign In) ، 2 = إنشاء حساب (Create Account)
mode = 1

#! دالة بتفضي كل الخانات وترجع الباسورد مخفي لما نبدل بين الوضعين
def clear_fields():
    global n
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    entry_password.config(show="*")
    btn_show.config(text="show")
    n = 1

#! دالة التبديل لوضع Sign In (بتخفي خانة الاسم وتظبط أماكن الإيميل والباسورد)
def show_signin():
    global mode
    mode = 1
    clear_fields()

    #! تغيير ألوان أزرار التبديل وعناوين الشاشة لتناسب تسجيل الدخول
    btn_signin_toggle.config(bg="#2E1E16", fg="white", font=("Segoe UI", 9, "bold"))
    btn_create_toggle.config(bg="#E5DED6", fg="#2E1E16", font=("Segoe UI", 9))
    lbl_welcome.config(text="Welcome back")
    lbl_subtitle.config(text="Sign in to manage your tickets")
    btn_submit.config(text="Sign In")

    #! إخفاء عنوان وخانة الاسم الكامل في وضع تسجيل الدخول
    lbl_name.place_forget()
    entry_name.place_forget()

    #! رجوع خانات الإيميل والباسورد وزرار الدخول لأماكنهم الطبيعية
    lbl_email.place(relx=0, rely=0.36)
    entry_email.place(relx=0, rely=0.415, relwidth=1.0, relheight=0.075)

    lbl_password.place(relx=0, rely=0.525)
    entry_password.place(relx=0, rely=0.58, relwidth=0.82, relheight=0.075)
    btn_show.place(relx=0.82, rely=0.58, relwidth=0.18, relheight=0.075)

    btn_submit.place(relx=0, rely=0.73, relwidth=1.0, relheight=0.085)

#! دالة التبديل لوضع Create Account (بتظهر خانة الاسم وتنزل الباقي لتحت)
def show_create():
    global mode
    mode = 2
    clear_fields()

    #! تغيير ألوان أزرار التبديل وعناوين الشاشة علشان تناسب إنشاء حساب جديد
    btn_create_toggle.config(bg="#2E1E16", fg="white", font=("Segoe UI", 9, "bold"))
    btn_signin_toggle.config(bg="#E5DED6", fg="#2E1E16", font=("Segoe UI", 9))
    lbl_welcome.config(text="Create account")
    lbl_subtitle.config(text="Sign up to start booking tickets")
    btn_submit.config(text="Create Account")

    #! إظهار عنوان وخانة الاسم الكامل في وضع إنشاء حساب جديد
    lbl_name.place(relx=0, rely=0.34)
    entry_name.place(relx=0, rely=0.39, relwidth=1.0, relheight=0.068)

    lbl_email.place(relx=0, rely=0.485)
    entry_email.place(relx=0, rely=0.535, relwidth=1.0, relheight=0.068)

    lbl_password.place(relx=0, rely=0.63)
    entry_password.place(relx=0, rely=0.68, relwidth=0.82, relheight=0.068)
    btn_show.place(relx=0.82, rely=0.68, relwidth=0.18, relheight=0.068)

    btn_submit.place(relx=0, rely=0.795, relwidth=1.0, relheight=0.085)

#! دالة قفل نافذة الدخول والانتقال للصفحة الرئيسية (جاهزة للربط مع home_ui)
def open_home_page():
    open_main_window(login_window)


#! دالة التأكد من صيغة الإيميل: حروف قبل @ وبعدها دومين فيه نقطة مش في الأول ولا الآخر
def is_valid_email(email):
    if "@" in email and "." in email and " " not in email:
        name, _, domain = email.partition("@")
        if name != "" and "@" not in domain and "." in domain and ".." not in domain and not domain.startswith(".") and not domain.endswith("."):
            return True
    return False

#! دالة التأكد إن الاسم عبارة عن حروف ومسافات فقط بدون أرقام أو رموز
def is_valid_name(name):
    if name.replace(" ", "").isalpha():
        return True
    return False

#! دالة فحص البيانات عند الضغط على زرار الدخول أو زرار Enter 
def submit(event=None):
    email = entry_email.get().strip()
    password = entry_password.get()

    #! فحص البيانات في حالة تسجيل الدخول 
    if mode == 1:
        if email == "" or password == "":
            messagebox.showwarning("Warning", "Please enter your email and password.")
        elif not is_valid_email(email):
            messagebox.showwarning("Warning", "Please enter a valid email address.")
        else:
            open_home_page()

    #! فحص البيانات في حالة إنشاء حساب جديد 
    else:
        name = entry_name.get().strip()
        if name == "" or email == "" or password == "":
            messagebox.showwarning("Warning", "Please fill in all fields.")
        elif not is_valid_name(name):
            messagebox.showwarning("Warning", "Name must contain letters only.")
        elif not is_valid_email(email):
            messagebox.showwarning("Warning", "Please enter a valid email address.")
        elif len(password) < 6:
            messagebox.showwarning("Warning", "Password must be at least 6 characters.")
        else:
            messagebox.showinfo("Success", "Account created successfully!")
            open_home_page()

#! اسم البرنامج متثبت بإحداثيات ثابتة في الركن العلوي على الشمال
lbl_logo = tk.Label(left_frame, text="PASSAGGIO", font=("Segoe UI Black", 17), bg="white", fg="#2E1E16")
lbl_logo.place(x=25, y=20)

#! عنوان الترحيب الرئيسي والوصف الصغير اللي تحته
lbl_welcome = tk.Label(form_frame, text="Welcome back", font=("Segoe UI", 19, "bold"), bg="white", fg="#2E1E16")
lbl_welcome.place(relx=0, rely=0.085)

lbl_subtitle = tk.Label(form_frame, text="Sign in to manage your tickets", font=("Segoe UI", 9), bg="white", fg="#71717A")
lbl_subtitle.place(relx=0, rely=0.165)

#! زرارين التبديل بين وضع Sign In ووضع Create Account
btn_signin_toggle = tk.Button(form_frame, text="Sign In", font=("Segoe UI", 9, "bold"), bg="#2E1E16", fg="white", activebackground="#2E1E16", activeforeground="white", bd=0, cursor="hand2", command=show_signin)
btn_signin_toggle.place(relx=0, rely=0.245, relwidth=0.5, relheight=0.072)

btn_create_toggle = tk.Button(form_frame, text="Create Account", font=("Segoe UI", 9), bg="#E5DED6", fg="#2E1E16", activebackground="#D8CFC5", activeforeground="#2E1E16", bd=0, cursor="hand2", command=show_create)
btn_create_toggle.place(relx=0.5, rely=0.245, relwidth=0.5, relheight=0.072)

#! عناصر الاسم الكامل (بتتجهز هنا ومبتظهرش غير لما نضغط Create Account)
lbl_name = tk.Label(form_frame, text="Full Name", font=("Segoe UI", 9, "bold"), bg="white", fg="#2E1E16")
entry_name = tk.Entry(form_frame, font=("Segoe UI", 10), bg="white", fg="#2E1E16", relief="solid", bd=1, highlightthickness=1, highlightbackground="#E4E4E7", highlightcolor="#2E1E16")

#! عنوان وخانة إدخال الإيميل
lbl_email = tk.Label(form_frame, text="Email", font=("Segoe UI", 9, "bold"), bg="white", fg="#2E1E16")
lbl_email.place(relx=0, rely=0.36)

entry_email = tk.Entry(form_frame, font=("Segoe UI", 10), bg="white", fg="#2E1E16", relief="solid", bd=1, highlightthickness=1, highlightbackground="#E4E4E7", highlightcolor="#2E1E16")
entry_email.place(relx=0, rely=0.415, relwidth=1.0, relheight=0.075)

#! عنوان وخانة إدخال الباسورد (واخدة 82% من العرض عشان تسيب مكان لزرار show)
lbl_password = tk.Label(form_frame, text="Password", font=("Segoe UI", 9, "bold"), bg="white", fg="#2E1E16")
lbl_password.place(relx=0, rely=0.525)

entry_password = tk.Entry(form_frame, font=("Segoe UI", 10), bg="white", fg="#2E1E16", relief="solid", bd=1, show="*", highlightthickness=1, highlightbackground="#E4E4E7", highlightcolor="#2E1E16")
entry_password.place(relx=0, rely=0.58, relwidth=0.82, relheight=0.075)

#! زرار إظهار وإخفاء الباسورد جنب خانة الباسورد (باقي الـ 18% من العرض)
btn_show = tk.Button(form_frame, text="show", relief="flat", bd=0, bg="#2E1E16", fg="white", activebackground="#3E2A20", activeforeground="white", font=("Segoe UI", 9, "bold"), cursor="hand2", command=click)
btn_show.place(relx=0.82, rely=0.58, relwidth=0.18, relheight=0.075)

#! زرار تنفيذ تسجيل الدخول أو إنشاء الحساب
btn_submit = tk.Button(form_frame, text="Sign In", font=("Segoe UI", 10, "bold"), bg="#2E1E16", fg="white", activebackground="#3E2A20", activeforeground="white", bd=0, cursor="hand2", command=submit)
btn_submit.place(relx=0, rely=0.73, relwidth=1.0, relheight=0.085)

#! ربط زرار Enter في الكيبورد بدالة submit لتسهيل الدخول
login_window.bind("<Return>", submit)


login_window.mainloop()