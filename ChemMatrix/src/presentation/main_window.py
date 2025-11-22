"""
Main Window for ChemMatrix Application
"""
import tkinter as tk
from tkinter import ttk
from .compounds_panel import CompoundsPanel
from .structure_canvas import StructureCanvas
from .modern_ui import CustomTitleBar, StatusBar, ModernButton
from .logo import BrandIdentity


class ChemMatrixMainWindow:
    def __init__(self, app_core):
        self.app_core = app_core
        self.brand_identity = BrandIdentity()
        self.root = tk.Tk()
        self.setup_main_window()
        self.create_ui_components()
        self.apply_theme()
        
    def setup_main_window(self):
        """Initialize main window"""
        self.root.title("ChemMatrix - Chemical Editor")
        self.root.geometry("1400x900")
        self.root.minsize(1200, 800)
        
    def create_ui_components(self):
        """Create UI components"""
        # Custom title bar
        self.title_bar = CustomTitleBar(self.root)
        
        # Main frame
        main_frame = tk.Frame(self.root, bg="#2D2D2D")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Compounds side panel
        self.compounds_panel = CompoundsPanel(main_frame, self.app_core)
        self.compounds_panel.pack(side=tk.LEFT, fill=tk.Y, padx=5, pady=5)
        
        # Structural display canvas
        self.structure_canvas = StructureCanvas(main_frame, self.app_core)
        self.structure_canvas.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Status bar
        self.status_bar = StatusBar(self.root)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def apply_theme(self):
        """Apply selected theme"""
        # Set basic theme
        self.root.configure(bg="#1E1E1E")
        
    def run(self):
        """Run the application"""
        self.root.mainloop()