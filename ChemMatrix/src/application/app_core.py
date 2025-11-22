"""
Application Core for ChemMatrix
"""
from .compound_manager import CompoundManager
from .file_processor import FileProcessor


class ApplicationCore:
    def __init__(self):
        self.compound_manager = CompoundManager()
        self.file_processor = FileProcessor()
        self.theme = "dark"
        
    def add_compound(self, file_path):
        """Add a compound from a file"""
        compound = self.file_processor.load_compound(file_path)
        if compound:
            self.compound_manager.add_compound(compound)
            return compound
        return None
        
    def get_compounds(self):
        """Get all compounds"""
        return self.compound_manager.get_compounds()
        
    def get_theme(self):
        """Get current theme"""
        return self.theme
        
    def set_theme(self, theme):
        """Set application theme"""
        self.theme = theme