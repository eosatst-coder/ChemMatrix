"""
Structure Canvas for displaying molecular structures
"""
import tkinter as tk
from tkinter import ttk
import tkinter.font as tkFont


class StructureCanvas(tk.Frame):
    def __init__(self, parent, app_core):
        super().__init__(parent, bg="#1E1E1E")
        self.app_core = app_core
        self.current_compound = None
        self.setup_canvas()
        
    def setup_canvas(self):
        """Setup the structure canvas"""
        # Create canvas for molecular structure display
        self.canvas = tk.Canvas(self, bg="white", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Add scrollbars if needed
        h_scrollbar = tk.Scrollbar(self, orient=tk.HORIZONTAL, command=self.canvas.xview)
        v_scrollbar = tk.Scrollbar(self, orient=tk.VERTICAL, command=self.canvas.yview)
        
        # Configure canvas scrolling
        self.canvas.configure(xscrollcommand=h_scrollbar.set, yscrollcommand=v_scrollbar.set)
        
        # Pack scrollbars
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind mouse wheel to canvas scrolling
        self.bind_mousewheel()
        
    def bind_mousewheel(self):
        """Bind mouse wheel to canvas scrolling"""
        def _on_mousewheel(event):
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        self.canvas.bind("<MouseWheel>", _on_mousewheel)
        
    def display_structure(self, compound):
        """Display molecular structure for the given compound"""
        self.current_compound = compound
        self.canvas.delete("all")  # Clear previous structure
        
        if compound:
            # Draw the molecular structure
            self.draw_molecular_structure(compound)
        else:
            # Draw a welcome message
            self.draw_welcome_message()
            
    def draw_molecular_structure(self, compound):
        """Draw the molecular structure"""
        # This would be implemented with the actual structure rendering
        # For now, we'll create a placeholder implementation
        
        # Get canvas dimensions
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        
        if width <= 1 or height <= 1:
            width, height = 600, 400  # Default size if not properly initialized
            
        # Draw molecule name
        self.canvas.create_text(
            width // 2, 30,
            text=f"Molecular Structure: {compound.name if hasattr(compound, 'name') else 'Unknown'}",
            font=("Arial", 16, "bold"),
            fill="black"
        )
        
        # Draw a placeholder structure
        # This would be replaced with actual structure rendering
        center_x, center_y = width // 2, height // 2
        
        # Draw some atoms and bonds as a placeholder
        atoms = [
            (center_x - 100, center_y, "C"),
            (center_x, center_y, "C"),
            (center_x + 100, center_y, "C"),
            (center_x - 50, center_y - 80, "O"),
            (center_x + 50, center_y - 80, "N")
        ]
        
        bonds = [
            ((center_x - 100, center_y), (center_x, center_y)),
            ((center_x, center_y), (center_x + 100, center_y)),
            ((center_x - 100, center_y), (center_x - 50, center_y - 80)),
            ((center_x + 100, center_y), (center_x + 50, center_y - 80))
        ]
        
        # Draw bonds
        for start, end in bonds:
            self.canvas.create_line(start[0], start[1], end[0], end[1], 
                                  width=2, fill="black")
        
        # Draw atoms
        for x, y, symbol in atoms:
            self.canvas.create_oval(x - 10, y - 10, x + 10, y + 10, 
                                  fill="lightblue", outline="black")
            self.canvas.create_text(x, y, text=symbol, font=("Arial", 12, "bold"))
    
    def draw_welcome_message(self):
        """Draw a welcome message when no structure is loaded"""
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        
        if width <= 1 or height <= 1:
            width, height = 600, 400  # Default size if not properly initialized
            
        welcome_text = "Welcome to ChemMatrix!\n\nSelect a compound from the list to view its structure."
        self.canvas.create_text(
            width // 2, height // 2,
            text=welcome_text,
            font=("Arial", 14),
            fill="gray",
            justify=tk.CENTER
        )