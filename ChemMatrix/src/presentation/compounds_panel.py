"""
Compounds Panel for ChemMatrix Application
"""
import tkinter as tk
from tkinter import ttk, filedialog
from .modern_ui import ModernButton


class CompoundsPanel(tk.Frame):
    def __init__(self, parent, app_core):
        super().__init__(parent, bg="#2D2D2D", width=300)
        self.app_core = app_core
        self.compounds = []
        self.setup_compounds_panel()
        
    def setup_compounds_panel(self):
        """Initialize compounds panel"""
        # Configure the frame
        self.pack_propagate(False)  # Keep the specified width
        
        # Create search bar
        self.create_search_bar()
        
        # Create compounds list
        self.create_compounds_list()
        
        # Create add button
        self.create_add_button()
        
    def create_search_bar(self):
        """Create search bar for compounds"""
        search_frame = tk.Frame(self, bg="#2D2D2D")
        search_frame.pack(fill=tk.X, padx=5, pady=5)
        
        search_label = tk.Label(search_frame, text="Search Compounds:", bg="#2D2D2D", fg="white")
        search_label.pack(anchor=tk.W)
        
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, bg="#404040", fg="white")
        search_entry.pack(fill=tk.X, pady=(5, 0))
        
    def create_compounds_list(self):
        """Create list of compounds"""
        list_frame = tk.Frame(self, bg="#2D2D2D")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create a listbox with scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.compounds_listbox = tk.Listbox(
            list_frame, 
            bg="#404040", 
            fg="white", 
            selectbackground="#0078D4",
            yscrollcommand=scrollbar.set
        )
        self.compounds_listbox.pack(fill=tk.BOTH, expand=True)
        
        scrollbar.config(command=self.compounds_listbox.yview)
        
    def create_add_button(self):
        """Add compound button"""
        self.add_button = ModernButton(
            self,
            text="➕ Add Compound",
            command=self.open_file_dialog,
            style="primary",
            size="medium"
        )
        self.add_button.pack(fill=tk.X, padx=5, pady=5)
        
    def open_file_dialog(self):
        """Open file dialog to add compound"""
        file_path = filedialog.askopenfilename(
            title="Select Compound File",
            filetypes=[
                ("Molecule files", "*.mol *.sdf *.smi *.smiles"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            # Add compound to the list
            compound_name = file_path.split("/")[-1]
            self.compounds_listbox.insert(tk.END, compound_name)
            # Process the compound file
            self.app_core.add_compound(file_path)