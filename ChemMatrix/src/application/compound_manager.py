"""
Compound Manager for ChemMatrix Application
"""
from ..domain.chemical_compound import ChemicalCompound


class CompoundManager:
    def __init__(self):
        self.compounds = []
        
    def add_compound(self, compound):
        """Add a compound to the manager"""
        if isinstance(compound, ChemicalCompound):
            self.compounds.append(compound)
        else:
            raise TypeError("Expected ChemicalCompound instance")
            
    def get_compounds(self):
        """Get all managed compounds"""
        return self.compounds
        
    def get_compound_by_name(self, name):
        """Get a compound by its name"""
        for compound in self.compounds:
            if compound.name == name:
                return compound
        return None
        
    def remove_compound(self, compound):
        """Remove a compound from the manager"""
        if compound in self.compounds:
            self.compounds.remove(compound)