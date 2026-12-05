import tkinter as tk
from pages import explore_button, mytickets_button, profile_button, adminpanel_button

# Main Window
def open_main_window(login_window):
    main_window = tk.Toplevel(login_window)
    main_window.geometry("1000x650")
    main_window.minsize(800, 500)
    main_window.resizable(True, True)
    main_window.title("Passaggio")
    main_window.configure(bg="#f0efeb")

    # Logo Icon
    main_window.logo_icon = tk.PhotoImage(file="assets/icon.png")
    main_window.iconphoto(True, main_window.logo_icon)

    # Colors
    BG_COLOR = "#f0efeb"
    SIDEBAR_COLOR = "#211d1a"
    HOVER_COLOR = "#36302b"
    TEXT_COLOR = "#f0efeb"

    # Sidebar
    nav_bar = tk.Frame(main_window,width=230,bg=SIDEBAR_COLOR)
    nav_bar.pack(side="left", fill="y")
    nav_bar.pack_propagate(False)
    nav_bar.columnconfigure(0, weight=1)

    # Main Frame
    main_frame = tk.Frame(main_window,bg=BG_COLOR)
    main_frame.pack(side="right",fill="both",expand=True)

    # Sidebar Variables
    is_expanded = True
    nav_buttons = []
    nav_items = [("🧭", "Explore Events"),("🎫", "My Tickets"),("👤", "Profile"),("⚙️", "Admin Panel"),]

    # Toggle Sidebar
    def toggle_sidebar():
        nonlocal is_expanded
        if is_expanded:
            # Collapse sidebar
            nav_bar.config(width=80)
            title_full.grid_remove()
            burger_btn.config(anchor="center",padx=0)
            logo_full.grid_configure(column=0,padx=0,sticky="s")
            for btn, icon, label in nav_buttons:
                btn.config(text=icon,anchor="center",padx=0)
            is_expanded = False
        else:
            # Expand sidebar
            nav_bar.config(width=230)
            title_full.grid()
            burger_btn.config(anchor="w",padx=20)
            logo_full.grid_configure(column=0,padx=(20, 5),sticky="s")
            for btn, icon, label in nav_buttons:
                btn.config(text=f"  {icon}   {label}",anchor="w",padx=20)
            is_expanded = True


    # Hamburger Button
    burger_btn = tk.Button(
        nav_bar,
        text="☰",
        font=("Segoe UI", 18),
        bg=SIDEBAR_COLOR,
        fg=TEXT_COLOR,
        bd=0,
        anchor="w",
        padx=20,
        activebackground=HOVER_COLOR,
        activeforeground=TEXT_COLOR,
        command=toggle_sidebar
    )
    burger_btn.grid(row=0,column=0,pady=(20, 25),sticky="ew")

    # Navigation Buttons
    commands = {"Explore Events": explore_button(main_frame), "My Tickets": mytickets_button(main_frame), "Profile": profile_button(main_frame), "Admin Panel": adminpanel_button(main_frame)}

    for idx, (icon, label) in enumerate(nav_items, start=1):
        btn = tk.Button(
            nav_bar,
            text=f"  {icon}   {label}",
            font=("Segoe UI", 12),
            bg=SIDEBAR_COLOR,
            fg=TEXT_COLOR,
            bd=0,
            anchor="w",
            padx=20,
            pady=12,
            activebackground=HOVER_COLOR,
            activeforeground=TEXT_COLOR,
            command=commands[label]
        )
        btn.grid(row=idx,column=0,sticky="ew")
        nav_buttons.append((btn, icon, label))

    # Spacer
    spacer_row = len(nav_items) + 1
    nav_bar.rowconfigure(spacer_row,weight=1)

    # Bottom Logo & Title
    bottom_row = spacer_row + 1
    bottom_frame = tk.Frame(nav_bar,bg=SIDEBAR_COLOR)
    bottom_frame.grid(row=bottom_row,column=0,sticky="ew",pady=25)
    bottom_frame.columnconfigure(0, weight=1)

    # Logo
    logo_full = tk.Label(bottom_frame,image=main_window.logo_icon,bg=SIDEBAR_COLOR)
    logo_full.grid(row=0,column=0,padx=(20, 5),sticky="s")

    # Title
    title_full = tk.Label(bottom_frame,text="Passaggio",font=("Segoe UI", 20),bg=SIDEBAR_COLOR,fg=TEXT_COLOR)
    title_full.grid(row=0,column=1,padx=(0, 30),sticky="sw")
    main_window.protocol("WM_DELETE_WINDOW", login_window.destroy)
    login_window.withdraw()