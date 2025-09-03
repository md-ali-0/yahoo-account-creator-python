"""
Main Window for Yahoo Account Creator
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import sys
import os
import json
import random
from utils.name_generator import NameGenerator
from utils.config_manager import ConfigManager

# Add the parent directory to the path to import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from controllers.account_controller import AccountController
from models.account import Account
from utils.helpers import validate_email, validate_password

class MainWindow:
    def __init__(self, root, login_window):
        self.root = root
        self.login_window = login_window
        self.root.title("MASS Yahoo Account Creator - 1.0.77.0")
        self.root.geometry("1024x600")
        self.root.resizable(True, True)
        
        # Center the window
        self.center_window()
        
        # Create UI elements
        self.create_menu()
        self.create_tabs()
        
        # Initialize variables
        self.is_creating = False
        self.account_controller = None
        self.config_manager = ConfigManager()
        self.name_generator = NameGenerator()
        
        # Initialize UI variables
        self.headless_var = tk.BooleanVar(value=self.config_manager.get("browser_settings", "headless", False))
        self.delay_var = tk.StringVar(value=str(self.config_manager.get("browser_settings", "delay_between_actions", 2)))

    def create_menu(self):
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Import Excel Data", command=self.import_excel_data)
        file_menu.add_command(label="Export To Excel", command=self.export_to_excel)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.on_closing)
        menu_bar.add_cascade(label="File", menu=file_menu)

        view_menu = tk.Menu(menu_bar, tearoff=0)
        view_menu.add_command(label="Internet Settings", command=self.show_internet_settings)
        view_menu.add_command(label="Proxy Settings", command=self.show_proxy_settings)
        menu_bar.add_cascade(label="View", menu=view_menu)

        tools_menu = tk.Menu(menu_bar, tearoff=0)
        tools_menu.add_command(label="Register Software", command=self.register_software)
        tools_menu.add_command(label="Buy Software", command=self.buy_software)
        tools_menu.add_command(label="Proxy Software", command=self.proxy_software)
        menu_bar.add_cascade(label="Tools", menu=tools_menu)

        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="Help", command=self.show_help)
        help_menu.add_command(label="About", command=self.show_about)
        menu_bar.add_cascade(label="Help", menu=help_menu)

    def create_tabs(self):
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True)

        self.create_excel_tab(notebook)
        self.create_proxy_tab(notebook)
        self.create_signup_tab(notebook)
        self.create_output_tab(notebook)

    def create_excel_tab(self, notebook):
        excel_frame = ttk.Frame(notebook, padding="10")
        notebook.add(excel_frame, text="Excel Data")

        # Add Excel data table
        columns = ("First Name", "Last Name", "Username", "Domain", "Password", "Birth Month", "Birth Day", "Birth Year", "Gender")
        self.excel_tree = ttk.Treeview(excel_frame, columns=columns, show="headings")
        self.excel_tree.pack(fill=tk.BOTH, expand=True)

        for col in columns:
            self.excel_tree.heading(col, text=col)
            self.excel_tree.column(col, width=100)

        # Add buttons
        button_frame = ttk.Frame(excel_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))

        ttk.Button(button_frame, text="Import Excel Data", command=self.import_excel_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Export To Excel", command=self.export_to_excel).pack(side=tk.LEFT, padx=5)

    def create_proxy_tab(self, notebook):
        proxy_frame = ttk.Frame(notebook, padding="10")
        notebook.add(proxy_frame, text="Proxy Settings")

        # Add proxy settings widgets
        ttk.Label(proxy_frame, text="Proxy Address:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.proxy_address_entry = ttk.Entry(proxy_frame, width=30)
        self.proxy_address_entry.grid(row=0, column=1, pady=5, padx=(10, 0))

        ttk.Label(proxy_frame, text="Proxy Port:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.proxy_port_entry = ttk.Entry(proxy_frame, width=30)
        self.proxy_port_entry.grid(row=1, column=1, pady=5, padx=(10, 0))

    def create_signup_tab(self, notebook):
        signup_frame = ttk.Frame(notebook, padding="10")
        notebook.add(signup_frame, text="Sign Up")

        # Add sign up widgets
        ttk.Label(signup_frame, text="First Name:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.first_name_entry = ttk.Entry(signup_frame, width=30)
        self.first_name_entry.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        # Random name generation
        name_btn = ttk.Button(signup_frame, text="Random Name", command=self.generate_random_name)
        name_btn.grid(row=0, column=2, padx=5)

        ttk.Label(signup_frame, text="Last Name:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.last_name_entry = ttk.Entry(signup_frame, width=30)
        self.last_name_entry.grid(row=1, column=1, pady=5, padx=(10, 0))

        ttk.Label(signup_frame, text="Email Domain:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.email_domain_entry = ttk.Entry(signup_frame, width=30)
        self.email_domain_entry.grid(row=2, column=1, pady=5, padx=(10, 0))

        ttk.Label(signup_frame, text="Password:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.password_entry = ttk.Entry(signup_frame, width=30, show="*")
        self.password_entry.grid(row=3, column=1, pady=5, padx=(10, 0))
        
        # Generate random password
        pass_btn = ttk.Button(signup_frame, text="Random Password", command=self.generate_random_password)
        pass_btn.grid(row=3, column=2, padx=5)

        ttk.Label(signup_frame, text="Birth Month:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.birth_month_entry = ttk.Entry(signup_frame, width=30)
        self.birth_month_entry.grid(row=4, column=1, pady=5, padx=(10, 0))

        ttk.Label(signup_frame, text="Birth Day:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.birth_day_entry = ttk.Entry(signup_frame, width=30)
        self.birth_day_entry.grid(row=5, column=1, pady=5, padx=(10, 0))

        ttk.Label(signup_frame, text="Birth Year:").grid(row=6, column=0, sticky=tk.W, pady=5)
        self.birth_year_entry = ttk.Entry(signup_frame, width=30)
        self.birth_year_entry.grid(row=6, column=1, pady=5, padx=(10, 0))

        ttk.Label(signup_frame, text="Gender:").grid(row=7, column=0, sticky=tk.W, pady=5)
        self.gender_var = tk.StringVar(value="m")
        ttk.Radiobutton(signup_frame, text="Male", value="m", variable=self.gender_var).grid(row=7, column=1, sticky=tk.W, pady=5)
        ttk.Radiobutton(signup_frame, text="Female", value="f", variable=self.gender_var).grid(row=8, column=1, sticky=tk.W, pady=5)

        # Create account button
        self.create_btn = ttk.Button(signup_frame, text="Create Account", command=self.start_creation)
        self.create_btn.grid(row=9, column=0, columnspan=2, pady=10)

        # Progress bar
        self.progress = ttk.Progressbar(signup_frame, mode='indeterminate')
        self.progress.grid(row=10, column=0, columnspan=2, pady=10, sticky=(tk.W, tk.E))

    def create_output_tab(self, notebook):
        output_frame = ttk.Frame(notebook, padding="10")
        notebook.add(output_frame, text="Output")

        # Add output widgets
        self.output_text = tk.Text(output_frame, wrap=tk.WORD, height=10)
        self.output_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        ttk.Button(output_frame, text="Delete Item", command=self.delete_item).pack(side=tk.LEFT, padx=5)
        ttk.Button(output_frame, text="Next", command=self.next_item).pack(side=tk.RIGHT, padx=5)

    def generate_random_name(self):
        """Generate random first and last names"""
        first_name, last_name = self.name_generator.get_random_name()
        self.first_name_entry.delete(0, tk.END)
        self.first_name_entry.insert(0, first_name)
        self.last_name_entry.delete(0, tk.END)
        self.last_name_entry.insert(0, last_name)
    
    def import_excel_data(self):
        """Import data from Excel file"""
        filename = filedialog.askopenfilename(
            title="Select Excel File",
            filetypes=[("Excel files", "*.xlsx *.xls"), ("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if not filename:
            return
            
        # In a real app, we would import Excel data here
        messagebox.showinfo("Import", f"Importing data from {filename}\nThis functionality is not implemented in the demo.")
    
    def export_to_excel(self):
        """Export data to Excel file"""
        filename = filedialog.asksaveasfilename(
            title="Save Excel File",
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if not filename:
            return
            
        # In a real app, we would export to Excel here
        messagebox.showinfo("Export", f"Exporting data to {filename}\nThis functionality is not implemented in the demo.")
        
    def show_internet_settings(self):
        """Show internet settings dialog"""
        messagebox.showinfo("Internet Settings", "Internet Settings dialog would appear here.")
        
    def show_proxy_settings(self):
        """Show proxy settings dialog"""
        # Apply proxy settings
        proxy_address = self.proxy_address_entry.get().strip()
        proxy_port = self.proxy_port_entry.get().strip()
        
        if not proxy_address or not proxy_port:
            messagebox.showerror("Error", "Please enter both proxy address and port")
            return
            
        # Save settings to config
        self.config_manager.set("browser_settings", "use_proxy", True)
        self.config_manager.set("browser_settings", "proxy_address", proxy_address)
        self.config_manager.set("browser_settings", "proxy_port", proxy_port)
        self.config_manager.save_config()
        
        messagebox.showinfo("Proxy Settings", "Proxy settings applied successfully!")
        
    def register_software(self):
        """Show software registration dialog"""
        messagebox.showinfo("Register Software", "Software Registration dialog would appear here.")
        
    def buy_software(self):
        """Show software purchase dialog"""
        messagebox.showinfo("Buy Software", "Software Purchase dialog would appear here.")
        
    def proxy_software(self):
        """Show proxy software dialog"""
        messagebox.showinfo("Proxy Software", "Proxy Software dialog would appear here.")
        
    def show_help(self):
        """Show help dialog"""
        messagebox.showinfo("Help", "Help information would appear here.")
        
    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo("About", "MASS Yahoo Account Creator\nVersion 1.0.7.0\n\nDeveloped by Moham")
        
    def delete_item(self):
        """Delete selected item"""
        messagebox.showinfo("Delete Item", "Delete Item functionality would be implemented here.")
        
    def next_item(self):
        """Go to next item"""
        messagebox.showinfo("Next Item", "Next Item functionality would be implemented here.")
        
    def generate_random_password(self):
        """Generate a random password"""
        length = self.config_manager.get("account_settings", "password_length", 10)
        include_special = self.config_manager.get("account_settings", "include_special_chars", True)
        include_numbers = self.config_manager.get("account_settings", "include_numbers", True)
        
        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if include_numbers:
            chars += "0123456789"
        if include_special:
            chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
            
        password = ''.join(random.choice(chars) for _ in range(length))
        self.password_entry.delete(0, tk.END)
        self.password_entry.insert(0, password)
        
    def log_message(self, message):
        """Add a message to the output log"""
        self.output_text.insert(tk.END, f"{message}\n")
        self.output_text.see(tk.END)
        
    def clear_logs(self):
        """Clear the output log"""
        self.output_text.delete(1.0, tk.END)

    def start_creation(self):
        """Start the account creation process"""
        if self.is_creating:
            messagebox.showwarning("Warning", "Account creation is already in progress!")
            return

        # Validate inputs
        if not self.validate_inputs():
            return

        # Disable button and start progress
        self.create_btn.config(state=tk.DISABLED)
        self.progress.start()
        self.is_creating = True

        # Start creation in a separate thread to prevent UI freezing
        thread = threading.Thread(target=self.create_account)
        thread.daemon = True
        thread.start()

    def validate_inputs(self):
        first_name = self.first_name_entry.get().strip()
        last_name = self.last_name_entry.get().strip()
        email_domain = self.email_domain_entry.get().strip()
        password = self.password_entry.get().strip()
        birth_month = self.birth_month_entry.get().strip()
        birth_day = self.birth_day_entry.get().strip()
        birth_year = self.birth_year_entry.get().strip()

        if not first_name or not last_name:
            messagebox.showerror("Error", "Please enter both first name and last name")
            return False
        if not email_domain:
            messagebox.showerror("Error", "Please enter an email domain")
            return False
        if not password:
            messagebox.showerror("Error", "Please enter a password")
            return False
        if not birth_month or not birth_day or not birth_year:
            messagebox.showerror("Error", "Please enter valid birth date information")
            return False

        return True

    def create_account(self):
        try:
            # Get input values
            first_name = self.first_name_entry.get().strip()
            last_name = self.last_name_entry.get().strip()
            email_domain = self.email_domain_entry.get().strip()
            password = self.password_entry.get().strip()
            birth_month = self.birth_month_entry.get().strip()
            birth_day = self.birth_day_entry.get().strip()
            birth_year = self.birth_year_entry.get().strip()
            gender = self.gender_var.get()

            # Create account model
            account = Account(
                first_name=first_name,
                last_name=last_name,
                email=f"{first_name.lower()}.{last_name.lower()}@{email_domain}",
                password=password,
                phone=None  # Phone number can be added later
            )

            self.log_message("Starting account creation process...")

            # Initialize account controller
            headless = self.headless_var.get()
            delay = int(self.delay_var.get())

            self.account_controller = AccountController(headless=headless, delay=delay)

            # Create account
            # Construct email from first name, last name and domain
            email = f"{first_name.lower()}.{last_name.lower()}@{email_domain}"
            # For now, we'll pass None for phone number
            phone = None
            success, message = self.account_controller.create_account(
                first_name, last_name, email, password, phone
            )

            if success:
                self.log_message(f"Success: {message}")
                self.root.after(0, lambda: messagebox.showinfo("Success", message))
            else:
                self.log_message(f"Error: {message}")
                self.root.after(0, lambda: messagebox.showerror("Error", message))

        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            self.log_message(error_msg)
            self.root.after(0, lambda: messagebox.showerror("Error", error_msg))
        finally:
            # Re-enable button and stop progress
            self.root.after(0, self.finish_creation)

    def finish_creation(self):
        self.create_btn.config(state=tk.NORMAL)
        self.progress.stop()
        self.is_creating = False

    def clear_logs(self):
        self.output_text.delete(1.0, tk.END)

    def back_to_login(self):
        if self.account_controller:
            self.account_controller.quit_driver()
        self.root.destroy()
        self.login_window.deiconify()

    def on_closing(self):
        if messagebox.askokcancel("Quit", "Do you want to quit the application?"):
            if self.account_controller:
                self.account_controller.quit_driver()
            self.root.destroy()
            self.login_window.destroy()

    def center_window(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def import_excel_data(self):
        # Implement Excel data import functionality
        pass

    def export_to_excel(self):
        # Implement Excel data export functionality
        pass

    def show_internet_settings(self):
        # Implement internet settings dialog
        pass

    def show_proxy_settings(self):
        # Implement proxy settings dialog
        pass

    def register_software(self):
        # Implement software registration dialog
        pass

    def buy_software(self):
        # Implement software purchase dialog
        pass

    def proxy_software(self):
        # Implement proxy software dialog
        pass

    def show_help(self):
        # Implement help dialog
        pass

    def show_about(self):
        # Implement about dialog
        pass

    def delete_item(self):
        # Implement item deletion functionality
        pass

    def next_item(self):
        # Implement next item functionality
        pass

if __name__ == "__main__":
    root = tk.Tk()
    app = MainWindow(root, None)
    root.mainloop()