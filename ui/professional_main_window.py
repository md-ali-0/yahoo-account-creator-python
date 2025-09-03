"""
Professional Main Window for Yahoo Account Creator
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import sys
import os
from utils.name_generator import NameGenerator
from utils.config_manager import ConfigManager

# Add the parent directory to the path to import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from controllers.account_controller import AccountController
from models.account import Account

class ProfessionalMainWindow:
    def __init__(self, root, login_window):
        self.root = root
        self.login_window = login_window
        self.root.title("Yahoo Auto Account Creator")
        self.root.geometry("1000x700")
        self.root.minsize(1000, 700)
        
        # Initialize variables
        self.is_creating = False
        self.account_controller = None
        self.config_manager = ConfigManager()
        self.name_generator = NameGenerator()
        
        # Initialize UI variables
        self.headless_var = tk.BooleanVar(value=self.config_manager.get("browser_settings", "headless", False))
        self.delay_var = tk.StringVar(value=str(self.config_manager.get("browser_settings", "delay_between_actions", 2)))
        
        # Create the professional UI layout
        self.create_professional_ui()
        
    def create_professional_ui(self):
        """Create a professional UI layout"""
        # Create main frames
        self.create_header()
        self.create_navigation()
        self.create_content_area()
        self.create_footer()
        
        # Show dashboard by default
        self.show_dashboard()
        
    def create_header(self):
        """Create the header with title and controls"""
        self.header_frame = ttk.Frame(self.root, height=60)
        self.header_frame.pack(fill=tk.X, padx=0, pady=0)
        self.header_frame.pack_propagate(False)
        
        # Title frame
        title_frame = ttk.Frame(self.header_frame)
        title_frame.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Logo/Icon
        logo_label = ttk.Label(title_frame, text="📧", font=("Arial", 20))
        logo_label.pack(side=tk.LEFT)
        
        # App title
        title_label = ttk.Label(title_frame, text="Yahoo Auto Account Creator", 
                               font=("Arial", 16, "bold"))
        title_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Control buttons
        control_frame = ttk.Frame(self.header_frame)
        control_frame.pack(side=tk.RIGHT, padx=20, pady=10)
        
        # Settings button
        settings_btn = ttk.Button(control_frame, text="⚙️ Settings", 
                                 command=self.show_settings, width=12)
        settings_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Exit button
        exit_btn = ttk.Button(control_frame, text="❌ Exit", 
                             command=self.on_closing, width=8)
        exit_btn.pack(side=tk.LEFT)
        
    def create_navigation(self):
        """Create the navigation tabs at the top"""
        self.nav_frame = ttk.Frame(self.root)
        self.nav_frame.pack(fill=tk.X, padx=0, pady=0)
        
        # Style for navigation buttons
        style = ttk.Style()
        style.configure("Nav.TButton", font=("Arial", 10), padding=6)
        
        # Navigation buttons with icons
        nav_buttons = [
            ("🏠 Dashboard", self.show_dashboard),
            ("🤖 Creator", self.show_creator),
            ("📂 Manager", self.show_manager),
            ("📜 Logs", self.show_logs)
        ]
        
        # Create buttons
        for text, command in nav_buttons:
            btn = ttk.Button(self.nav_frame, text=text, command=command, 
                            style="Nav.TButton", width=15)
            btn.pack(side=tk.LEFT, padx=2, pady=5)
            
    def create_content_area(self):
        """Create the main content area"""
        self.content_frame = ttk.Frame(self.root)
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def create_footer(self):
        """Create the footer with status"""
        self.footer_frame = ttk.Frame(self.root, height=30)
        self.footer_frame.pack(fill=tk.X, padx=0, pady=0)
        self.footer_frame.pack_propagate(False)
        
        # Copyright
        copyright_label = ttk.Label(self.footer_frame, 
                                   text="© 2025 Yahoo Auto Creator")
        copyright_label.pack(side=tk.LEFT, padx=20, pady=5)
        
        # Status
        self.status_label = ttk.Label(self.footer_frame, 
                                     text="🔴 Idle")
        self.status_label.pack(side=tk.RIGHT, padx=20, pady=5)
        
    def clear_content(self):
        """Clear the content area"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
    def show_dashboard(self):
        """Show the dashboard view"""
        self.clear_content()
        
        # Dashboard title
        title_label = ttk.Label(self.content_frame, 
                               text="Dashboard", 
                               font=("Arial", 18, "bold"))
        title_label.pack(anchor=tk.W, padx=10, pady=(0, 20))
        
        # Stats frame
        stats_frame = ttk.Frame(self.content_frame)
        stats_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Stats cards
        stats_data = [
            ("✅ Total Accounts", "0", "Accounts created successfully"),
            ("❌ Failed Attempts", "0", "Failed account creations"),
            ("📂 Stored Accounts", "0", "Accounts saved locally")
        ]
        
        for i, (title, value, desc) in enumerate(stats_data):
            card_frame = ttk.LabelFrame(stats_frame, text=title, padding=15)
            card_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
            
            value_label = ttk.Label(card_frame, text=value, 
                                   font=("Arial", 20, "bold"))
            value_label.pack(pady=5)
            
            desc_label = ttk.Label(card_frame, text=desc, 
                                  font=("Arial", 9))
            desc_label.pack()
            
        # Recent activities
        activities_frame = ttk.LabelFrame(self.content_frame, 
                                         text="Recent Activities", padding=10)
        activities_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=20)
        
        # Activities table
        columns = ("Time", "Action", "Status", "Details")
        self.activities_tree = ttk.Treeview(activities_frame, columns=columns, 
                                           show="headings", height=8)
        
        # Define column headings
        for col in columns:
            self.activities_tree.heading(col, text=col)
            self.activities_tree.column(col, width=150)
            
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(activities_frame, orient=tk.VERTICAL, 
                                   command=self.activities_tree.yview)
        h_scrollbar = ttk.Scrollbar(activities_frame, orient=tk.HORIZONTAL, 
                                   command=self.activities_tree.xview)
        self.activities_tree.configure(yscrollcommand=v_scrollbar.set, 
                                      xscrollcommand=h_scrollbar.set)
        
        # Pack treeview and scrollbars
        self.activities_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Sample data
        sample_data = [
            ("10:30:15", "App Started", "Success", "Application initialized"),
            ("10:32:45", "Account Created", "Success", "user123@yahoo.com"),
            ("10:35:22", "Creation Failed", "Error", "Captcha required"),
            ("10:40:10", "Account Created", "Success", "test456@yahoo.com"),
            ("10:45:30", "Process Started", "Info", "Batch creation initiated")
        ]
        
        for item in sample_data:
            self.activities_tree.insert("", tk.END, values=item)
            
    def show_creator(self):
        """Show the account creator view"""
        self.clear_content()
        
        # Creator title
        title_label = ttk.Label(self.content_frame, 
                               text="Account Creator", 
                               font=("Arial", 18, "bold"))
        title_label.pack(anchor=tk.W, padx=10, pady=(0, 20))
        
        # Main creator frame
        creator_frame = ttk.Frame(self.content_frame)
        creator_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Settings
        left_frame = ttk.LabelFrame(creator_frame, text="Creation Settings", 
                                   padding=15, width=400)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_frame.pack_propagate(False)
        
        # Settings form
        settings = [
            ("Number of Accounts:", "count"),
            ("Proxy Mode:", "proxy"),
            ("Captcha Solver:", "captcha"),
            ("Thread Count:", "threads"),
            ("Save Location:", "location")
        ]
        
        self.settings_vars = {}
        
        for i, (label_text, var_name) in enumerate(settings):
            label = ttk.Label(left_frame, text=label_text)
            label.pack(anchor=tk.W, pady=(0, 5))
            
            if var_name == "count":
                self.settings_vars[var_name] = tk.StringVar(value="1")
                spinbox = tk.Spinbox(left_frame, from_=1, to=100, 
                                   textvariable=self.settings_vars[var_name], 
                                   width=20)
                spinbox.pack(fill=tk.X, pady=(0, 15))
                
            elif var_name == "proxy":
                self.settings_vars[var_name] = tk.StringVar(value="None")
                proxy_combo = ttk.Combobox(left_frame, 
                                          textvariable=self.settings_vars[var_name],
                                          values=["None", "Single Proxy", "Proxy List"],
                                          state="readonly", width=20)
                proxy_combo.pack(fill=tk.X, pady=(0, 15))
                
            elif var_name == "captcha":
                self.settings_vars[var_name] = tk.StringVar(value="Manual")
                captcha_combo = ttk.Combobox(left_frame,
                                            textvariable=self.settings_vars[var_name],
                                            values=["Manual", "2Captcha API"],
                                            state="readonly", width=20)
                captcha_combo.pack(fill=tk.X, pady=(0, 15))
                
            elif var_name == "threads":
                self.settings_vars[var_name] = tk.StringVar(value="1")
                threads_combo = ttk.Combobox(left_frame,
                                            textvariable=self.settings_vars[var_name],
                                            values=["1", "5", "10", "20"],
                                            state="readonly", width=20)
                threads_combo.pack(fill=tk.X, pady=(0, 15))
                
            elif var_name == "location":
                location_frame = ttk.Frame(left_frame)
                location_frame.pack(fill=tk.X, pady=(0, 15))
                
                self.settings_vars[var_name] = tk.StringVar(value="C:/Accounts")
                location_entry = ttk.Entry(location_frame, 
                                          textvariable=self.settings_vars[var_name])
                location_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
                
                browse_btn = ttk.Button(location_frame, text="Browse", 
                                       command=self.browse_location, width=8)
                browse_btn.pack(side=tk.RIGHT, padx=(5, 0))
                
        # Start button
        self.start_btn = ttk.Button(left_frame, text="🚀 START CREATION", 
                                   command=self.start_creation,
                                   style="Accent.TButton")
        self.start_btn.pack(fill=tk.X, pady=(20, 10))
        
        # Progress bar
        self.progress = ttk.Progressbar(left_frame, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=(0, 20))
        
        # Right panel - Console
        right_frame = ttk.LabelFrame(creator_frame, text="Console Output", 
                                    padding=10)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Console text area
        self.console_text = tk.Text(right_frame, wrap=tk.WORD, height=20)
        console_scrollbar = ttk.Scrollbar(right_frame, orient=tk.VERTICAL,
                                         command=self.console_text.yview)
        self.console_text.configure(yscrollcommand=console_scrollbar.set)
        
        self.console_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        console_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Sample console output
        sample_logs = [
            "Application started successfully",
            "Loaded configuration settings",
            "Ready to create accounts",
            "Use the form on the left to configure creation settings"
        ]
        
        for log in sample_logs:
            self.console_text.insert(tk.END, f"> {log}\n")
        self.console_text.see(tk.END)
        
    def show_manager(self):
        """Show the account manager view"""
        self.clear_content()
        
        # Manager title
        title_label = ttk.Label(self.content_frame, 
                               text="Account Manager", 
                               font=("Arial", 18, "bold"))
        title_label.pack(anchor=tk.W, padx=10, pady=(0, 20))
        
        # Search frame
        search_frame = ttk.Frame(self.content_frame)
        search_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        search_label = ttk.Label(search_frame, text="Search:")
        search_label.pack(side=tk.LEFT)
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, 
                                width=30)
        search_entry.pack(side=tk.LEFT, padx=(10, 5))
        
        search_btn = ttk.Button(search_frame, text="🔍 Search", 
                               command=self.search_accounts)
        search_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Action buttons
        action_frame = ttk.Frame(search_frame)
        action_frame.pack(side=tk.RIGHT)
        
        export_btn = ttk.Button(action_frame, text="📤 Export", 
                               command=self.export_accounts)
        export_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        copy_btn = ttk.Button(action_frame, text="📋 Copy", 
                             command=self.copy_selected)
        copy_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        delete_btn = ttk.Button(action_frame, text="🗑️ Delete", 
                               command=self.delete_selected)
        delete_btn.pack(side=tk.LEFT)
        
        # Accounts table
        table_frame = ttk.Frame(self.content_frame)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        columns = ("Username", "Password", "Email", "Proxy", "Status", "Created")
        self.accounts_tree = ttk.Treeview(table_frame, columns=columns, 
                                         show="headings", height=15)
        
        # Define columns
        for col in columns:
            self.accounts_tree.heading(col, text=col)
            self.accounts_tree.column(col, width=120)
            
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL,
                                   command=self.accounts_tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL,
                                   command=self.accounts_tree.xview)
        self.accounts_tree.configure(yscrollcommand=v_scrollbar.set,
                                    xscrollcommand=h_scrollbar.set)
        
        # Pack elements
        self.accounts_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Sample data
        sample_accounts = [
            ("user123", "pass456***", "user123@yahoo.com", "192.168.1.1:8080", "Active", "2025-04-05"),
            ("test456", "test789***", "test456@yahoo.com", "10.0.0.1:3128", "Inactive", "2025-04-05"),
            ("demo789", "demo012***", "demo789@outlook.com", "None", "Active", "2025-04-05")
        ]
        
        for account in sample_accounts:
            self.accounts_tree.insert("", tk.END, values=account)
            
    def show_logs(self):
        """Show the logs view"""
        self.clear_content()
        
        # Logs title
        title_label = ttk.Label(self.content_frame, 
                               text="Application Logs", 
                               font=("Arial", 18, "bold"))
        title_label.pack(anchor=tk.W, padx=10, pady=(0, 20))
        
        # Filter frame
        filter_frame = ttk.Frame(self.content_frame)
        filter_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        filter_label = ttk.Label(filter_frame, text="Filter:")
        filter_label.pack(side=tk.LEFT)
        
        self.log_filter_var = tk.StringVar(value="All")
        filter_combo = ttk.Combobox(filter_frame, 
                                   textvariable=self.log_filter_var,
                                   values=["All", "Success", "Error", "Info"],
                                   state="readonly", width=15)
        filter_combo.pack(side=tk.LEFT, padx=(10, 5))
        
        apply_btn = ttk.Button(filter_frame, text="Apply", 
                              command=self.apply_filter)
        apply_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        clear_btn = ttk.Button(filter_frame, text="Clear Logs", 
                              command=self.clear_logs)
        clear_btn.pack(side=tk.RIGHT)
        
        # Logs text area
        logs_frame = ttk.Frame(self.content_frame)
        logs_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.logs_text = tk.Text(logs_frame, wrap=tk.WORD)
        logs_scrollbar = ttk.Scrollbar(logs_frame, orient=tk.VERTICAL,
                                      command=self.logs_text.yview)
        self.logs_text.configure(yscrollcommand=logs_scrollbar.set)
        
        self.logs_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        logs_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Sample logs
        sample_logs = [
            "[2025-04-05 10:30:15] INFO: Application started successfully",
            "[2025-04-05 10:32:45] SUCCESS: Account created for user123@yahoo.com",
            "[2025-04-05 10:35:22] ERROR: Failed to create account - Captcha required",
            "[2025-04-05 10:40:10] SUCCESS: Account created for test456@yahoo.com",
            "[2025-04-05 10:45:30] INFO: Account creation process started"
        ]
        
        for log in sample_logs:
            self.logs_text.insert(tk.END, f"{log}\n")
        self.logs_text.see(tk.END)
        
    def show_settings(self):
        """Show the settings view"""
        self.clear_content()
        
        # Settings title
        title_label = ttk.Label(self.content_frame, 
                               text="Application Settings", 
                               font=("Arial", 18, "bold"))
        title_label.pack(anchor=tk.W, padx=10, pady=(0, 20))
        
        # Settings notebook
        settings_notebook = ttk.Notebook(self.content_frame)
        settings_notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # General settings tab
        general_frame = ttk.Frame(settings_notebook, padding=20)
        settings_notebook.add(general_frame, text="General")
        
        general_label = ttk.Label(general_frame, 
                                 text="General Settings", 
                                 font=("Arial", 12, "bold"))
        general_label.pack(anchor=tk.W, pady=(0, 20))
        
        # Proxy settings tab
        proxy_frame = ttk.Frame(settings_notebook, padding=20)
        settings_notebook.add(proxy_frame, text="Proxy")
        
        proxy_label = ttk.Label(proxy_frame, 
                               text="Proxy Settings", 
                               font=("Arial", 12, "bold"))
        proxy_label.pack(anchor=tk.W, pady=(0, 20))
        
        # Proxy list
        proxy_list_frame = ttk.Frame(proxy_frame)
        proxy_list_frame.pack(fill=tk.BOTH, expand=True)
        
        self.proxy_listbox = tk.Listbox(proxy_list_frame, height=10)
        proxy_scrollbar = ttk.Scrollbar(proxy_list_frame, orient=tk.VERTICAL,
                                       command=self.proxy_listbox.yview)
        self.proxy_listbox.configure(yscrollcommand=proxy_scrollbar.set)
        
        self.proxy_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        proxy_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Sample proxies
        sample_proxies = [
            "192.168.1.1:8080",
            "10.0.0.1:3128",
            "proxy.example.com:8080"
        ]
        
        for proxy in sample_proxies:
            self.proxy_listbox.insert(tk.END, proxy)
            
        # Proxy buttons
        proxy_btn_frame = ttk.Frame(proxy_frame)
        proxy_btn_frame.pack(fill=tk.X, pady=10)
        
        add_proxy_btn = ttk.Button(proxy_btn_frame, text="Add Proxy")
        add_proxy_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        remove_proxy_btn = ttk.Button(proxy_btn_frame, text="Remove Proxy")
        remove_proxy_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        upload_proxy_btn = ttk.Button(proxy_btn_frame, text="Upload List")
        upload_proxy_btn.pack(side=tk.LEFT)
        
        # Account settings tab
        account_frame = ttk.Frame(settings_notebook, padding=20)
        settings_notebook.add(account_frame, text="Account")
        
        account_label = ttk.Label(account_frame, 
                                 text="Account Generation Settings", 
                                 font=("Arial", 12, "bold"))
        account_label.pack(anchor=tk.W, pady=(0, 20))
        
    def browse_location(self):
        """Browse for save location"""
        directory = filedialog.askdirectory()
        if directory:
            self.settings_vars["location"].set(directory)
            
    def start_creation(self):
        """Start account creation process"""
        if self.is_creating:
            messagebox.showwarning("Warning", "Account creation is already in progress!")
            return
            
        # Update status
        self.status_label.config(text="🟢 Running")
        self.is_creating = True
        
        # Start progress bar
        self.progress.start()
        
        # Disable start button
        self.start_btn.config(state=tk.DISABLED)
        
        # Add log message
        self.console_text.insert(tk.END, f"> Starting account creation process...\n")
        self.console_text.see(tk.END)
        
        # In a real implementation, this would start the actual account creation
        # For now, we'll just simulate the process
        self.root.after(3000, self.finish_creation)
        
    def finish_creation(self):
        """Finish account creation process"""
        self.is_creating = False
        self.progress.stop()
        self.start_btn.config(state=tk.NORMAL)
        self.status_label.config(text="🔴 Idle")
        self.console_text.insert(tk.END, "> Account creation process completed.\n")
        self.console_text.see(tk.END)
        
    def search_accounts(self):
        """Search accounts"""
        search_term = self.search_var.get()
        messagebox.showinfo("Search", f"Searching for: {search_term}")
        
    def export_accounts(self):
        """Export accounts"""
        messagebox.showinfo("Export", "Export functionality would be implemented here.")
        
    def copy_selected(self):
        """Copy selected accounts"""
        messagebox.showinfo("Copy", "Copy functionality would be implemented here.")
        
    def delete_selected(self):
        """Delete selected accounts"""
        messagebox.showinfo("Delete", "Delete functionality would be implemented here.")
        
    def apply_filter(self):
        """Apply log filter"""
        filter_value = self.log_filter_var.get()
        messagebox.showinfo("Filter", f"Applied filter: {filter_value}")
        
    def clear_logs(self):
        """Clear logs"""
        self.logs_text.delete(1.0, tk.END)
        messagebox.showinfo("Logs", "Logs cleared successfully.")
        
    def on_closing(self):
        """Handle window closing"""
        if messagebox.askokcancel("Quit", "Do you want to quit the application?"):
            self.root.destroy()
            if self.login_window:
                self.login_window.destroy()