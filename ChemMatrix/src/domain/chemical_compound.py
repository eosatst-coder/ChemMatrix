"""
Chemical Compound Domain Model for ChemMatrix
"""


class ChemicalCompound:
    def __init__(self, name="Unknown", formula="Unknown", smiles=None, mol=None):
        self.name = name
        self.formula = formula
        self.smiles = smiles
        self.mol = mol
        self.atoms = []
        self.bonds = []
        self.properties = {}
        
    def add_atom(self, atom):
        """Add an atom to the compound"""
        self.atoms.append(atom)
        
    def add_bond(self, bond):
        """Add a bond to the compound"""
        self.bonds.append(bond)
        
    def get_molecular_weight(self):
        """Calculate molecular weight"""
        # This would be calculated based on atoms
        return self.properties.get('molecular_weight', 0)
        
    def get_atom_count(self):
        """Get the number of atoms"""
        return len(self.atoms)
        
    def get_bond_count(self):
        """Get the number of bonds"""
        return len(self.bonds)
        
    def __str__(self):
        return f"ChemicalCompound(name={self.name}, formula={self.formula})"
        
    def __repr__(self):
        return self.__str__()