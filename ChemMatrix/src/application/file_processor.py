"""
File Processor for ChemMatrix Application
"""
from ..domain.chemical_compound import ChemicalCompound


class FileProcessor:
    def __init__(self):
        self.supported_formats = ['.mol', '.sdf', '.smi', '.smiles']
        
    def load_compound(self, file_path):
        """Load a compound from a file"""
        import os
        
        # Check if file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
            
        # Check if file format is supported
        _, ext = os.path.splitext(file_path)
        if ext.lower() not in self.supported_formats:
            raise ValueError(f"Unsupported file format: {ext}")
            
        # For now, create a basic compound object
        # In a real implementation, this would parse the molecular file
        name = os.path.basename(file_path)
        compound = ChemicalCompound(name=name, formula="Unknown")
        
        # Here we would actually parse the molecular structure from the file
        # For now, just return a basic compound object
        return compound