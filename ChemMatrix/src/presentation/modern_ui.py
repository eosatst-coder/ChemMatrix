"""
Modern UI Components for ChemMatrix Application
"""
import tkinter as tk
from tkinter import ttk


class CustomTitleBar(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#1E1E1E", height=30)
        self.pack_propagate(False)
        
        # Title label
        title_label = tk.Label(
            self, 
            text="ChemMatrix - Chemical Editor", 
            bg="#1E1E1E", 
            fg="white", 
            font=("Arial", 10, "bold")
        )
        title_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Window controls
        self.create_window_controls()
        
    def create_window_controls(self):
        """Create window control buttons"""
        controls_frame = tk.Frame(self, bg="#1E1E1E")
        controls_frame.pack(side=tk.RIGHT, padx=5, pady=2)
        
        # Minimize button
        min_btn = tk.Button(
            controls_frame, 
            text="−", 
            bg="#1E1E1E", 
            fg="white", 
            bd=0, 
            font=("Arial", 12),
            width=3,
            command=self.minimize_window
        )
        min_btn.pack(side=tk.LEFT, padx=1)
        
        # Maximize button
        max_btn = tk.Button(
            controls_frame, 
            text="□", 
            bg="#1E1E1E", 
            fg="white", 
            bd=0, 
            font=("Arial", 10),
            width=3,
            command=self.maximize_window
        )
        max_btn.pack(side=tk.LEFT, padx=1)
        
        # Close button
        close_btn = tk.Button(
            controls_frame, 
            text="✕", 
            bg="#1E1E1E", 
            fg="white", 
            bd=0, 
            font=("Arial", 10),
            width=3,
            command=self.close_window
        )
        close_btn.pack(side=tk.LEFT, padx=1)
        
    def minimize_window(self):
        """Minimize the window"""
        self.winfo_toplevel().iconify()
        
    def maximize_window(self):
        """Maximize or restore the window"""
        # Toggle maximize state
        is_maximized = self.winfo_toplevel().wm_attributes("-zoomed")
        self.winfo_toplevel().wm_attributes("-zoomed", not is_maximized)
        
    def close_window(self):
        """Close the window"""
        self.winfo_toplevel().destroy()


class StatusBar(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#2D2D2D", height=25)
        self.pack_propagate(False)
        
        # Status label
        self.status_label = tk.Label(
            self, 
            text="Ready", 
            bg="#2D2D2D", 
            fg="white", 
            anchor=tk.W
        )
        self.status_label.pack(side=tk.LEFT, padx=10, pady=2)
        
        # Progress bar (hidden by default)
        self.progress = ttk.Progressbar(self, mode='indeterminate')
        self.progress.pack(side=tk.RIGHT, padx=10, pady=5, fill=tk.X)
        self.progress.pack_forget()  # Hide initially
        
    def update_status(self, message):
        """Update status message"""
        self.status_label.config(text=message)
        
    def show_progress(self):
        """Show progress bar"""
        self.progress.pack(side=tk.RIGHT, padx=10, pady=5, fill=tk.X)
        self.progress.start()
        
    def hide_progress(self):
        """Hide progress bar"""
        self.progress.stop()
        self.progress.pack_forget()


class ModernButton(tk.Button):
    def __init__(self, parent, text, command, style="primary", size="medium"):
        # Set button style based on parameters
        bg_color = "#0078D4" if style == "primary" else "#505050"
        fg_color = "white"
        padx, pady = (10, 5) if size == "medium" else (5, 3)
        
        super().__init__(
            parent,
            text=text,
            command=command,
            bg=bg_color,
            fg=fg_color,
            bd=0,
            relief=tk.FLAT,
            padx=padx,
            pady=pady,
            font=("Arial", 10 if size == "medium" else 8)
        )
        
        # Bind hover effects
        self.default_bg = bg_color
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        
    def on_enter(self, event):
        """Change button color on hover"""
        # Lighten the background color
        self.config(bg="#106EBE")
        
    def on_leave(self, event):
        """Restore button color when mouse leaves"""
        self.config(bg=self.default_bg)