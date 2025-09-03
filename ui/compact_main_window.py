import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import sys
import os
import json
import random
import logging
import time
from datetime import datetime

# Add the parent directory to the path to import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.name_generator import NameGenerator
from utils.config_manager import ConfigManager
from controllers.account_controller import AccountController
from models.account import Account

class CompactMainWindow:
    def __init__(self, root, login_window):
        self.root = root
        self.login_window = login_window
        self.root.title("Yahoo Account Creator")
        # Set larger window size for better layout
        self.root.geometry("1000x700")
        self.root.resizable(False, False)  # Fixed size
        
        # Configure styles
        self.setup_styles()
        
        # Initialize variables
        self.is_creating = False
        self.account_controller = None
        self.config_manager = ConfigManager()
        self.name_generator = NameGenerator()
        self.created_accounts = []
        
        # Initialize UI variables
        self.headless_var = tk.BooleanVar(value=self.config_manager.get("browser_settings", "headless", False))
        self.delay_var = tk.StringVar(value=str(self.config_manager.get("browser_settings", "delay_between_actions", 2)))
        self.account_count_var = tk.StringVar(value="1")
        self.thread_count_var = tk.StringVar(value="1")
        self.domain_var = tk.StringVar(value=self.config_manager.get("account_settings", "default_domain", "yahoo.com"))
        self.password_length_var = tk.StringVar(value=str(self.config_manager.get("account_settings", "password_length", 10)))
        self.include_numbers_var = tk.BooleanVar(value=self.config_manager.get("account_settings", "include_numbers", True))
        self.include_special_var = tk.BooleanVar(value=self.config_manager.get("account_settings", "include_special_chars", True))
        self.auto_save_var = tk.BooleanVar(value=self.config_manager.get("account_settings", "auto_save_accounts", True))
        self.save_path_var = tk.StringVar(value=self.config_manager.get("account_settings", "save_path", "created_accounts.csv"))
        self.use_proxy_var = tk.BooleanVar(value=self.config_manager.get("browser_settings", "use_proxy", False))
        self.proxy_address_var = tk.StringVar(value=self.config_manager.get("browser_settings", "proxy_address", ""))
        self.proxy_port_var = tk.StringVar(value=self.config_manager.get("browser_settings", "proxy_port", ""))
        
        # Create the enhanced UI layout
        self.create_compact_ui()
        
        # Show dashboard by default
        self.show_dashboard()
        
        # Handle window closing
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def setup_styles(self):
        """Setup enhanced styles for a modern look"""
        style = ttk.Style()
        
        # Modern color scheme
        colors = {
            'primary': '#3b82f6',    # Blue
            'secondary': '#6b7280',  # Gray
            'background': '#f9fafb', # Light gray
            'surface': '#ffffff',    # White
            'header': '#1e40af',     # Dark blue
            'footer': '#1f2937',     # Dark gray
            'success': '#22c55e',    # Green
            'error': '#ef4444',      # Red
            'text': '#111827',       # Dark gray
            'muted': '#6b7280'       # Muted gray
        }
        
        # Configure frame styles
        style.configure("Header.TFrame", background=colors['header'])
        style.configure("Nav.TFrame", background=colors['primary'])
        style.configure("Content.TFrame", background=colors['background'])
        style.configure("Footer.TFrame", background=colors['footer'])
        style.configure("Card.TFrame", background=colors['surface'], relief="flat", borderwidth=2)
        style.configure("Section.TFrame", background=colors['surface'])
        
        # Configure label styles
        style.configure("Header.TLabel", background=colors['header'], foreground="#ffffff", font=("Helvetica", 14, "bold"))
        style.configure("Title.TLabel", font=("Helvetica", 16, "bold"), foreground=colors['text'])
        style.configure("Subtitle.TLabel", font=("Helvetica", 12), foreground=colors['muted'])
        style.configure("Footer.TLabel", background=colors['footer'], foreground="#d1d5db", font=("Helvetica", 10))
        style.configure("CardTitle.TLabel", font=("Helvetica", 12, "bold"), foreground=colors['text'])
        style.configure("CardText.TLabel", font=("Helvetica", 10), foreground=colors['muted'])
        
        # Configure button styles
        style.configure("Nav.TButton", font=("Helvetica", 10), padding=8, background=colors['primary'], foreground="#ffffff")
        style.map("Nav.TButton", background=[('active', colors['secondary'])])
        style.configure("Primary.TButton", font=("Helvetica", 10, "bold"), padding=8, background=colors['primary'], foreground="#ffffff")
        style.map("Primary.TButton", background=[('active', '#2563eb')])
        style.configure("Secondary.TButton", font=("Helvetica", 10), padding=8, background=colors['secondary'], foreground="#ffffff")
        style.map("Secondary.TButton", background=[('active', '#4b5563')])
        style.configure("Danger.TButton", font=("Helvetica", 10), padding=8, background=colors['error'], foreground="#ffffff")
        style.map("Danger.TButton", background=[('active', '#dc2626')])
        
        # Configure entry styles
        style.configure("TEntry", fieldbackground=colors['surface'], padding=6, font=("Helvetica", 10))
        
        # Configure notebook styles
        style.configure("TNotebook", background=colors['background'])
        style.configure("TNotebook.Tab", font=("Helvetica", 10), padding=8)
        
        # Configure treeview
        style.configure("Treeview", font=("Helvetica", 10), rowheight=28)
        style.configure("Treeview.Heading", font=("Helvetica", 10, "bold"), background=colors['secondary'], foreground="#ffffff")

    def create_compact_ui(self):
        """Create enhanced UI layout with better spacing"""
        # Create main frames with consistent padding
        self.create_header()
        self.create_navigation()
        self.create_content_area()
        self.create_footer()

    def create_header(self):
        """Create header with improved spacing and styling"""
        self.header_frame = ttk.Frame(self.root, style="Header.TFrame", height=60)
        self.header_frame.pack(fill=tk.X, padx=0, pady=0)
        self.header_frame.pack_propagate(False)
        
        # Title
        title_label = ttk.Label(self.header_frame, text="📧 Yahoo Account Creator", 
                            style="Header.TLabel")
        title_label.pack(side=tk.LEFT, padx=15, pady=15)
        
        # Spacer
        spacer = ttk.Frame(self.header_frame, style="Header.TFrame")
        spacer.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Control buttons
        control_frame = ttk.Frame(self.header_frame, style="Header.TFrame")
        control_frame.pack(side=tk.RIGHT, padx=15, pady=10)
        
        # Settings button
        settings_btn = ttk.Button(control_frame, text="⚙️ Settings", 
                                command=self.show_settings, style="Secondary.TButton")
        settings_btn.pack(side=tk.LEFT, padx=(0, 8))
        
        # Exit button
        exit_btn = ttk.Button(control_frame, text="❌ Exit", 
                            command=self.on_closing, style="Danger.TButton")
        exit_btn.pack(side=tk.LEFT)

    def create_navigation(self):
        """Create navigation with better spacing"""
        self.nav_frame = ttk.Frame(self.root, style="Nav.TFrame", height=50)
        self.nav_frame.pack(fill=tk.X, padx=0, pady=0)
        self.nav_frame.pack_propagate(False)
        
        # Navigation buttons with icons and text
        nav_buttons = [
            ("🏠 Dashboard", self.show_dashboard),
            ("🤖 Creator", self.show_creator),
            ("📂 Manager", self.show_manager),
            ("📜 Logs", self.show_logs)
        ]
        
        # Create buttons with even spacing
        for text, command in nav_buttons:
            btn = ttk.Button(self.nav_frame, text=text, command=command, 
                            style="Nav.TButton")
            btn.pack(side=tk.LEFT, padx=6, pady=8)

    def create_content_area(self):
        """Create content area with better padding"""
        self.content_frame = ttk.Frame(self.root, style="Content.TFrame", padding=10)
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def create_footer(self):
        """Create footer with improved styling"""
        self.footer_frame = ttk.Frame(self.root, style="Footer.TFrame", height=40)
        self.footer_frame.pack(fill=tk.X, padx=0, pady=0)
        self.footer_frame.pack_propagate(False)
        
        # Status
        self.status_label = ttk.Label(self.footer_frame, 
                                    text="🔴 Idle", 
                                    style="Footer.TLabel")
        self.status_label.pack(side=tk.RIGHT, padx=15, pady=10)

    def clear_content(self):
        """Clear the content area"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_dashboard(self):
        """Show enhanced dashboard view"""
        self.clear_content()
        
        # Dashboard title
        title_label = ttk.Label(self.content_frame, text="Dashboard", style="Title.TLabel")
        title_label.pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        # Stats frame
        stats_frame = ttk.Frame(self.content_frame, style="Content.TFrame")
        stats_frame.pack(fill=tk.X, padx=15, pady=10)
        
        # Stats cards with shadow effect
        stats_data = [
            ("✅ Accounts Created", str(len(self.created_accounts))),
            ("⚙️ Active Threads", "0"),
            ("📂 Save Location", self.save_path_var.get().split("/")[-1])
        ]
        
        for title, value in stats_data:
            card_frame = ttk.Frame(stats_frame, style="Card.TFrame", padding=10)
            card_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
            
            title_label = ttk.Label(card_frame, text=title, style="CardTitle.TLabel")
            title_label.pack(pady=(0, 5))
            
            value_label = ttk.Label(card_frame, text=value, font=("Helvetica", 14, "bold"), foreground="#3b82f6")
            value_label.pack()
        
        # Recent activities
        activities_frame = ttk.LabelFrame(self.content_frame, text="Recent Activities", padding=10)
        activities_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Activities table
        columns = ("Time", "Action", "Status")
        self.activities_tree = ttk.Treeview(activities_frame, columns=columns, show="headings", height=10)
        
        # Define column headings
        for col in columns:
            self.activities_tree.heading(col, text=col)
            self.activities_tree.column(col, width=120)
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(activities_frame, orient=tk.VERTICAL, command=self.activities_tree.yview)
        self.activities_tree.configure(yscrollcommand=v_scrollbar.set)
        
        # Pack treeview and scrollbars
        self.activities_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Sample data
        sample_data = [
            (datetime.now().strftime("%H:%M"), "App Started", "Success"),
            (datetime.now().strftime("%H:%M"), "UI Loaded", "Success"),
        ]
        
        for item in sample_data:
            self.activities_tree.insert("", tk.END, values=item)

    def show_creator(self):
        """Show enhanced account creator view"""
        self.clear_content()
        
        # Creator title
        title_label = ttk.Label(self.content_frame, text="Account Creator", style="Title.TLabel")
        title_label.pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        # Main creator frame
        creator_frame = ttk.Frame(self.content_frame, style="Content.TFrame")
        creator_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        # Left panel - Settings
        left_frame = ttk.LabelFrame(creator_frame, text="Settings", padding=15)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10), pady=5)
        
        # Settings form (compact)
        settings = [
            ("Accounts:", self.account_count_var, "spinbox"),
            ("Threads:", self.thread_count_var, "combo", ["1", "2", "5", "10"]),
            ("Domain:", self.domain_var, "entry"),
            ("Pass Length:", self.password_length_var, "spinbox"),
            ("Numbers:", self.include_numbers_var, "check"),
            ("Special:", self.include_special_var, "check"),
            ("Auto Save:", self.auto_save_var, "check"),
        ]
        
        # Create settings widgets
        for i, setting in enumerate(settings):
            if len(setting) == 3:
                label_text, var, widget_type = setting
                values = None
            else:
                label_text, var, widget_type, values = setting
                
            row_frame = ttk.Frame(left_frame)
            row_frame.pack(fill=tk.X, pady=8)
            
            label = ttk.Label(row_frame, text=label_text, font=("Helvetica", 10))
            label.pack(side=tk.LEFT)
            
            if widget_type == "spinbox":
                spinbox = tk.Spinbox(row_frame, from_=1, to=50, textvariable=var, width=10, font=("Helvetica", 10))
                spinbox.pack(side=tk.RIGHT)
                
            elif widget_type == "combo":
                combo_values = values if values is not None else []
                combo = ttk.Combobox(row_frame, textvariable=var, values=combo_values, state="readonly", width=10, font=("Helvetica", 10))
                combo.pack(side=tk.RIGHT)
                
            elif widget_type == "entry":
                entry = ttk.Entry(row_frame, textvariable=var, width=15, font=("Helvetica", 10))
                entry.pack(side=tk.RIGHT)
                
            elif widget_type == "check":
                check = ttk.Checkbutton(row_frame, variable=var)
                check.pack(side=tk.RIGHT)
        
        # Proxy settings
        proxy_frame = ttk.Frame(left_frame)
        proxy_frame.pack(fill=tk.X, pady=8)
        
        ttk.Label(proxy_frame, text="Use Proxy:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        ttk.Checkbutton(proxy_frame, variable=self.use_proxy_var).pack(side=tk.RIGHT)
        
        # Proxy details (shown when use proxy is checked)
        self.proxy_details_frame = ttk.Frame(left_frame)
        self.proxy_details_frame.pack(fill=tk.X, pady=8)
        self.proxy_details_frame.pack_forget()  # Hidden by default
        
        ttk.Label(self.proxy_details_frame, text="Address:", font=("Helvetica", 10)).pack(anchor=tk.W)
        ttk.Entry(self.proxy_details_frame, textvariable=self.proxy_address_var, width=20, font=("Helvetica", 10)).pack(fill=tk.X, pady=(0, 5))
        
        ttk.Label(self.proxy_details_frame, text="Port:", font=("Helvetica", 10)).pack(anchor=tk.W)
        ttk.Entry(self.proxy_details_frame, textvariable=self.proxy_port_var, width=20, font=("Helvetica", 10)).pack(fill=tk.X)
        
        # Bind proxy checkbox to show/hide proxy settings
        self.use_proxy_var.trace('w', self.toggle_proxy_settings)
        
        # Action buttons
        button_frame = ttk.Frame(left_frame)
        button_frame.pack(fill=tk.X, pady=15)
        
        self.start_btn = ttk.Button(button_frame, text="🚀 Start Creation", 
                                command=self.start_creation, style="Primary.TButton")
        self.start_btn.pack(fill=tk.X, pady=(0, 5))
        
        self.stop_btn = ttk.Button(button_frame, text="⏹️ Stop Creation", 
                                command=self.stop_creation, style="Danger.TButton")
        self.stop_btn.pack(fill=tk.X)
        self.stop_btn.config(state=tk.DISABLED)
        
        # Progress bar
        self.progress = ttk.Progressbar(left_frame, mode='indeterminate', length=200)
        self.progress.pack(fill=tk.X, pady=10)
        
        # Right panel - Console
        right_frame = ttk.LabelFrame(creator_frame, text="Console", padding=10)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Console text area
        self.console_text = tk.Text(right_frame, wrap=tk.WORD, height=18, bg="#1f2937", fg="#e5e7eb", font=("Consolas", 10))
        console_scrollbar = ttk.Scrollbar(right_frame, orient=tk.VERTICAL, command=self.console_text.yview)
        self.console_text.configure(yscrollcommand=console_scrollbar.set)
        
        self.console_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        console_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Sample console output
        self.log_message("Application started")
        self.log_message("Configure settings and click Start")

    def toggle_proxy_settings(self, *args):
        """Show or hide proxy settings based on checkbox"""
        if self.use_proxy_var.get():
            self.proxy_details_frame.pack(fill=tk.X, pady=8)
        else:
            self.proxy_details_frame.pack_forget()

    def show_manager(self):
        """Show enhanced account manager view"""
        self.clear_content()
        
        # Manager title
        title_label = ttk.Label(self.content_frame, text="Account Manager", style="Title.TLabel")
        title_label.pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        # Search frame
        search_frame = ttk.Frame(self.content_frame, style="Content.TFrame")
        search_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=25, font=("Helvetica", 10))
        search_entry.pack(side=tk.LEFT, padx=(0, 8))
        
        search_btn = ttk.Button(search_frame, text="🔍 Search", command=self.search_accounts, style="Secondary.TButton")
        search_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Action buttons
        action_frame = ttk.Frame(search_frame, style="Content.TFrame")
        action_frame.pack(side=tk.RIGHT)
        
        export_btn = ttk.Button(action_frame, text="📤 Export", command=self.export_accounts, style="Secondary.TButton")
        export_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        copy_btn = ttk.Button(action_frame, text="📋 Copy", command=self.copy_selected, style="Secondary.TButton")
        copy_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        delete_btn = ttk.Button(action_frame, text="🗑️ Delete", command=self.delete_selected, style="Danger.TButton")
        delete_btn.pack(side=tk.LEFT)
        
        # Accounts table
        table_frame = ttk.Frame(self.content_frame, style="Content.TFrame")
        table_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        columns = ("Username", "Password", "Email", "Status")
        self.accounts_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Define columns
        for col in columns:
            self.accounts_tree.heading(col, text=col)
            self.accounts_tree.column(col, width=150)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.accounts_tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.accounts_tree.xview)
        self.accounts_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Pack elements
        self.accounts_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Sample data
        sample_accounts = [
            ("user123", "pass***", "user123@yahoo.com", "Active"),
            ("test456", "test***", "test456@yahoo.com", "Inactive"),
            ("demo789", "demo***", "demo789@yahoo.com", "Active")
        ]
        
        for account in sample_accounts:
            self.accounts_tree.insert("", tk.END, values=account)

    def show_logs(self):
        """Show enhanced logs view"""
        self.clear_content()
        
        # Logs title
        title_label = ttk.Label(self.content_frame, text="Application Logs", style="Title.TLabel")
        title_label.pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        # Filter frame
        filter_frame = ttk.Frame(self.content_frame, style="Content.TFrame")
        filter_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        
        self.log_filter_var = tk.StringVar(value="All")
        filter_combo = ttk.Combobox(filter_frame, textvariable=self.log_filter_var,
                                values=["All", "Success", "Error", "Info"],
                                state="readonly", width=12, font=("Helvetica", 10))
        filter_combo.pack(side=tk.LEFT, padx=(0, 8))
        
        apply_btn = ttk.Button(filter_frame, text="Apply Filter", command=self.apply_filter, style="Secondary.TButton")
        apply_btn.pack(side=tk.LEFT, padx=(0, 8))
        
        clear_btn = ttk.Button(filter_frame, text="Clear Logs", command=self.clear_logs, style="Danger.TButton")
        clear_btn.pack(side=tk.RIGHT)
        
        # Logs text area
        logs_frame = ttk.Frame(self.content_frame, style="Content.TFrame")
        logs_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        self.logs_text = tk.Text(logs_frame, wrap=tk.WORD, bg="#1f2937", fg="#e5e7eb", font=("Consolas", 10))
        logs_scrollbar = ttk.Scrollbar(logs_frame, orient=tk.VERTICAL, command=self.logs_text.yview)
        self.logs_text.configure(yscrollcommand=logs_scrollbar.set)
        
        self.logs_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        logs_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Sample logs
        sample_logs = [
            f"[{datetime.now().strftime('%H:%M')}] INFO: Application started",
            f"[{datetime.now().strftime('%H:%M')}] SUCCESS: UI loaded",
        ]
        
        for log in sample_logs:
            self.logs_text.insert(tk.END, f"{log}\n")
        self.logs_text.see(tk.END)

    def show_settings(self):
        """Show enhanced settings view"""
        self.clear_content()
        
        # Settings title
        title_label = ttk.Label(self.content_frame, text="Settings", style="Title.TLabel")
        title_label.pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        # Settings notebook
        settings_notebook = ttk.Notebook(self.content_frame)
        settings_notebook.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        # General settings tab
        general_frame = ttk.Frame(settings_notebook, padding=15)
        settings_notebook.add(general_frame, text="General")
        
        # Browser settings
        browser_frame = ttk.LabelFrame(general_frame, text="Browser Settings", padding=15)
        browser_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Headless mode
        headless_frame = ttk.Frame(browser_frame)
        headless_frame.pack(fill=tk.X, pady=8)
        ttk.Label(headless_frame, text="Headless Mode:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        ttk.Checkbutton(headless_frame, variable=self.headless_var).pack(side=tk.RIGHT)
        
        # Delay between actions
        delay_frame = ttk.Frame(browser_frame)
        delay_frame.pack(fill=tk.X, pady=8)
        ttk.Label(delay_frame, text="Delay (sec):", font=("Helvetica", 10)).pack(side=tk.LEFT)
        delay_spinbox = tk.Spinbox(delay_frame, from_=0, to=10, textvariable=self.delay_var, width=10, font=("Helvetica", 10))
        delay_spinbox.pack(side=tk.RIGHT)
        
        # Account settings
        account_frame = ttk.LabelFrame(general_frame, text="Account Settings", padding=15)
        account_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Default domain
        domain_frame = ttk.Frame(account_frame)
        domain_frame.pack(fill=tk.X, pady=8)
        ttk.Label(domain_frame, text="Default Domain:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        ttk.Entry(domain_frame, textvariable=self.domain_var, width=20, font=("Helvetica", 10)).pack(side=tk.RIGHT)
        
        # Password settings
        password_frame = ttk.Frame(account_frame)
        password_frame.pack(fill=tk.X, pady=8)
        ttk.Label(password_frame, text="Password Length:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        password_spinbox = tk.Spinbox(password_frame, from_=6, to=50, textvariable=self.password_length_var, width=10, font=("Helvetica", 10))
        password_spinbox.pack(side=tk.RIGHT)
        
        # Include numbers
        numbers_frame = ttk.Frame(account_frame)
        numbers_frame.pack(fill=tk.X, pady=8)
        ttk.Label(numbers_frame, text="Include Numbers:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        ttk.Checkbutton(numbers_frame, variable=self.include_numbers_var).pack(side=tk.RIGHT)
        
        # Include special characters
        special_frame = ttk.Frame(account_frame)
        special_frame.pack(fill=tk.X, pady=8)
        ttk.Label(special_frame, text="Special Characters:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        ttk.Checkbutton(special_frame, variable=self.include_special_var).pack(side=tk.RIGHT)
        
        # Auto save
        save_frame = ttk.Frame(account_frame)
        save_frame.pack(fill=tk.X, pady=8)
        ttk.Label(save_frame, text="Auto Save:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        ttk.Checkbutton(save_frame, variable=self.auto_save_var).pack(side=tk.RIGHT)
        
        # Save path
        path_frame = ttk.Frame(account_frame)
        path_frame.pack(fill=tk.X, pady=8)
        ttk.Label(path_frame, text="Save Path:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        path_entry = ttk.Entry(path_frame, textvariable=self.save_path_var, width=20, font=("Helvetica", 10))
        path_entry.pack(side=tk.LEFT, padx=(5, 5))
        ttk.Button(path_frame, text="Browse", command=self.browse_save_location, style="Secondary.TButton").pack(side=tk.LEFT)
        
        # Proxy settings tab
        proxy_frame = ttk.Frame(settings_notebook, padding=15)
        settings_notebook.add(proxy_frame, text="Proxy")
        
        # Use proxy
        use_proxy_frame = ttk.Frame(proxy_frame)
        use_proxy_frame.pack(fill=tk.X, pady=8)
        ttk.Label(use_proxy_frame, text="Use Proxy:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        ttk.Checkbutton(use_proxy_frame, variable=self.use_proxy_var).pack(side=tk.RIGHT)
        
        # Proxy address
        proxy_address_frame = ttk.Frame(proxy_frame)
        proxy_address_frame.pack(fill=tk.X, pady=8)
        ttk.Label(proxy_address_frame, text="Proxy Address:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        ttk.Entry(proxy_address_frame, textvariable=self.proxy_address_var, width=20, font=("Helvetica", 10)).pack(side=tk.RIGHT)
        
        # Proxy port
        proxy_port_frame = ttk.Frame(proxy_frame)
        proxy_port_frame.pack(fill=tk.X, pady=8)
        ttk.Label(proxy_port_frame, text="Proxy Port:", font=("Helvetica", 10)).pack(side=tk.LEFT)
        ttk.Entry(proxy_port_frame, textvariable=self.proxy_port_var, width=20, font=("Helvetica", 10)).pack(side=tk.RIGHT)
        
        # Action buttons
        button_frame = ttk.Frame(general_frame)
        button_frame.pack(fill=tk.X, pady=15)
        
        ttk.Button(button_frame, text="Save Settings", command=self.save_settings, style="Primary.TButton").pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(button_frame, text="Reset Settings", command=self.reset_settings, style="Secondary.TButton").pack(side=tk.LEFT)

    def browse_save_location(self):
        """Browse for save location"""
        filename = filedialog.asksaveasfilename(
            title="Select Save Location",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.save_path_var.set(filename)

    def save_settings(self):
        """Save application settings"""
        try:
            # Update config manager
            self.config_manager.set("browser_settings", "headless", self.headless_var.get())
            self.config_manager.set("browser_settings", "delay_between_actions", int(self.delay_var.get()))
            self.config_manager.set("browser_settings", "use_proxy", self.use_proxy_var.get())
            self.config_manager.set("browser_settings", "proxy_address", self.proxy_address_var.get())
            self.config_manager.set("browser_settings", "proxy_port", self.proxy_port_var.get())
            self.config_manager.set("account_settings", "default_domain", self.domain_var.get())
            self.config_manager.set("account_settings", "password_length", int(self.password_length_var.get()))
            self.config_manager.set("account_settings", "include_numbers", self.include_numbers_var.get())
            self.config_manager.set("account_settings", "include_special_chars", self.include_special_var.get())
            self.config_manager.set("account_settings", "auto_save_accounts", self.auto_save_var.get())
            self.config_manager.set("account_settings", "save_path", self.save_path_var.get())
            
            # Save to file
            self.config_manager.save_config()
            
            messagebox.showinfo("Settings", "Settings saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save settings: {str(e)}")

    def reset_settings(self):
        """Reset settings to defaults"""
        if messagebox.askyesno("Reset", "Are you sure you want to reset all settings?"):
            # Reset variables to defaults
            self.headless_var.set(False)
            self.delay_var.set("2")
            self.domain_var.set("yahoo.com")
            self.password_length_var.set("10")
            self.include_numbers_var.set(True)
            self.include_special_var.set(True)
            self.auto_save_var.set(True)
            self.save_path_var.set("created_accounts.csv")
            self.use_proxy_var.set(False)
            self.proxy_address_var.set("")
            self.proxy_port_var.set("")
            
            messagebox.showinfo("Settings", "Settings reset to defaults!")

    def start_creation(self):
        """Start account creation process"""
        if self.is_creating:
            messagebox.showwarning("Warning", "Account creation is already in progress!")
            return
            
        # Validate inputs
        try:
            account_count = int(self.account_count_var.get())
            if account_count <= 0:
                raise ValueError("Account count must be positive")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid account count")
            return
            
        # Update status
        self.status_label.config(text="🟢 Running")
        self.is_creating = True
        
        # Start progress bar
        self.progress.start()
        
        # Disable start button, enable stop button
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        
        # Add log message
        self.log_message(f"Starting creation of {account_count} account(s)...")
        
        # Start creation in a separate thread
        thread = threading.Thread(target=self.create_accounts_thread, args=(account_count,))
        thread.daemon = True
        thread.start()

    def stop_creation(self):
        """Stop account creation process"""
        self.is_creating = False
        self.log_message("Stopping account creation process...")

    def create_accounts_thread(self, account_count):
        """Create accounts in a separate thread"""
        try:
            # Initialize account controller
            headless = self.headless_var.get()
            delay = int(self.delay_var.get())
            
            self.account_controller = AccountController(headless=headless, delay=delay)
            
            # Create accounts
            for i in range(account_count):
                if not self.is_creating:  # Check if user stopped the process
                    break
                    
                # Generate random account data
                first_name, last_name = self.name_generator.get_random_name()
                username = f"{first_name.lower()}{last_name.lower()}{random.randint(100, 999)}"
                email = f"{username}@{self.domain_var.get()}"
                password = self.generate_random_password()
                
                # Log the creation attempt
                self.root.after(0, lambda msg=f"Creating {i+1}/{account_count}: {email}": self.log_message(msg))
                
                # Create account
                success, message = self.account_controller.create_account(
                    first_name, last_name, email, password, None
                )
                
                # Log result
                if success:
                    self.root.after(0, lambda msg=f"✓ Success: {message}": self.log_message(msg))
                    # Add to created accounts
                    account_data = {
                        "username": username,
                        "password": password,
                        "email": email,
                        "status": "Created",
                        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    self.created_accounts.append(account_data)
                else:
                    self.root.after(0, lambda msg=f"✗ Error: {message}": self.log_message(msg))
                
                # Update progress in UI
                self.root.after(0, lambda progress=i+1: self.update_progress(progress, account_count))
                
                # Delay between accounts
                time.sleep(delay)
                
        except Exception as e:
            self.root.after(0, lambda msg=f"✗ Error: {str(e)}": self.log_message(msg))
        finally:
            # Finish creation process
            self.root.after(0, self.finish_creation)

    def update_progress(self, current, total):
        """Update progress in UI"""
        pass  # Progress is shown through console messages

    def generate_random_password(self):
        """Generate a random password based on settings"""
        length = int(self.password_length_var.get())
        include_numbers = self.include_numbers_var.get()
        include_special = self.include_special_var.get()
        
        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if include_numbers:
            chars += "0123456789"
        if include_special:
            chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
            
        return ''.join(random.choice(chars) for _ in range(length))

    def finish_creation(self):
        """Finish account creation process"""
        self.is_creating = False
        self.progress.stop()
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.status_label.config(text="🔴 Idle")
        self.log_message("Account creation process completed.")
        
        # Update dashboard stats
        self.update_dashboard_stats()

    def update_dashboard_stats(self):
        """Update dashboard statistics"""
        pass

    def log_message(self, message):
        """Add a message to the console log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.console_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.console_text.see(tk.END)
        try:
            if hasattr(self, 'logs_text') and self.logs_text:
                self.logs_text.insert(tk.END, f"[{datetime.now().strftime('%H:%M:%S')}] INFO: {message}\n")
                self.logs_text.see(tk.END)
        except tk.TclError:
            pass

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
        messagebox.showinfo("Logs", "Logs cleared successfully!")

    def on_closing(self):
        """Handle window closing"""
        if messagebox.askokcancel("Quit", "Are you sure you want to close the application?"):
            if self.account_controller:
                self.account_controller.quit_driver()
            self.root.destroy()
            if self.login_window:
                self.login_window.destroy()