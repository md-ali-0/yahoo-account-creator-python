"""
Professional Login Window for Yahoo Account Creator
"""

import tkinter as tk
from tkinter import messagebox
from ui.compact_main_window import CompactMainWindow


class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Yahoo Account Creator - Login")
        self.root.geometry("500x600")
        self.root.resizable(False, False)

        # Center the window
        self.center_window()

        # Create UI
        self.create_widgets()

    def center_window(self):
        """Center the window on the screen"""
        self.root.update_idletasks()
        width, height = 500, 600
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def create_widgets(self):
        """Create all UI widgets with professional design"""

        # Background
        self.root.configure(bg="#f3f4f6")

        # Gradient header
        header = tk.Canvas(self.root, height=120, width=500, bd=0, highlightthickness=0)
        header.pack(fill=tk.X)
        header.create_rectangle(0, 0, 500, 120, fill="#1e3a8a", outline="")
        header.create_text(
            250,
            60,
            text="📧 Yahoo Account Creator",
            font=("Segoe UI", 22, "bold"),
            fill="white",
        )

        # Card Frame (Shadow effect)
        shadow = tk.Frame(self.root, bg="#d1d5db")
        shadow.place(relx=0.5, rely=0.5, anchor="center", width=360, height=400)

        card = tk.Frame(shadow, bg="white", bd=0, relief=tk.FLAT)
        card.place(x=-8, y=-8, width=360, height=400)

        # Title
        title = tk.Label(
            card,
            text="Sign In",
            font=("Segoe UI", 18, "bold"),
            bg="white",
            fg="#1e3a8a",
        )
        title.pack(pady=(25, 10))

        # Form area
        form = tk.Frame(card, bg="white")
        form.pack(pady=10, padx=30, fill=tk.X)

        # Username
        tk.Label(
            form,
            text="Username",
            font=("Segoe UI", 10, "bold"),
            bg="white",
            fg="#374151",
        ).pack(anchor="w", pady=(5, 0))

        self.username_entry = tk.Entry(
            form, font=("Segoe UI", 11), width=28, relief="flat", bg="#f9fafb"
        )
        self.username_entry.pack(pady=(5, 15), ipady=8)

        # Password
        tk.Label(
            form,
            text="Password",
            font=("Segoe UI", 10, "bold"),
            bg="white",
            fg="#374151",
        ).pack(anchor="w", pady=(5, 0))

        self.password_entry = tk.Entry(
            form,
            font=("Segoe UI", 11),
            width=28,
            relief="flat",
            bg="#f9fafb",
            show="*",
        )
        self.password_entry.pack(pady=(5, 10), ipady=8)

        # Remember Me
        self.remember_var = tk.BooleanVar()
        remember = tk.Checkbutton(
            form,
            text="Remember me",
            variable=self.remember_var,
            font=("Segoe UI", 9),
            bg="white",
            fg="#374151",
            activebackground="white",
            selectcolor="white",
        )
        remember.pack(anchor="w", pady=(0, 15))

        # Buttons
        btn_frame = tk.Frame(form, bg="white")
        btn_frame.pack(fill=tk.X, pady=10)

        login_btn = tk.Button(
            btn_frame,
            text="LOGIN",
            command=self.login,
            font=("Segoe UI", 10, "bold"),
            bg="#1e3a8a",
            fg="white",
            activebackground="#1e40af",
            activeforeground="white",
            relief="flat",
            width=12,
            height=2,
        )
        login_btn.pack(side=tk.LEFT, padx=5)

        demo_btn = tk.Button(
            btn_frame,
            text="DEMO MODE",
            command=self.demo_login,
            font=("Segoe UI", 10, "bold"),
            bg="#f3f4f6",
            fg="#1e3a8a",
            activebackground="#e5e7eb",
            activeforeground="#1e3a8a",
            relief="flat",
            width=12,
            height=2,
        )
        demo_btn.pack(side=tk.LEFT, padx=5)

        # Footer
        footer = tk.Label(
            card,
            text="© 2025 Yahoo Account Creator",
            font=("Segoe UI", 8),
            bg="white",
            fg="#9ca3af",
        )
        footer.pack(side=tk.BOTTOM, pady=15)

        # Bind enter
        self.root.bind("<Return>", lambda e: self.login())
        self.username_entry.focus()

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        self.open_main_window()

    def demo_login(self):
        self.open_main_window()

    def open_main_window(self):
        self.root.withdraw()
        main_window = tk.Toplevel(self.root)
        CompactMainWindow(main_window, self.root)
