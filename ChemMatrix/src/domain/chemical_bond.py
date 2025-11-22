"""
Chemical Bond Domain Model for ChemMatrix
"""


class ChemicalBond:
    def __init__(self, atom1, atom2, bond_type="SINGLE", stereo=None):
        self.atom1 = atom1  # First atom in the bond
        self.atom2 = atom2  # Second atom in the bond
        self.bond_type = bond_type  # SINGLE, DOUBLE, TRIPLE, AROMATIC
        self.stereo = stereo  # Stereochemistry information
        self.is_aromatic = False
        self.rotation_allowed = True
        
        # Set properties based on bond type
        self._set_bond_properties()
        
    def _set_bond_properties(self):
        """Set properties based on bond type"""
        properties = {
            'SINGLE': {
                'electron_pairs': 1,
                'rotation': True,
                'length': 1.54,
                'angle': 109.5,  # Tetrahedral
                'representation': '─'
            },
            'DOUBLE': {
                'electron_pairs': 2,
                'rotation': False,
                'length': 1.34,
                'angle': 120.0,  # Trigonal planar
                'representation': '═'
            },
            'TRIPLE': {
                'electron_pairs': 3,
                'rotation': False,
                'length': 1.20,
                'angle': 180.0,  # Linear
                'representation': '≡'
            },
            'AROMATIC': {
                'electron_pairs': 1.5,  # Delocalized
                'rotation': False,
                'length': 1.40,
                'angle': 120.0,  # Usually trigonal planar
                'representation': '⏀'
            }
        }
        
        if self.bond_type in properties:
            props = properties[self.bond_type]
            self.electron_pairs = props['electron_pairs']
            self.rotation_allowed = props['rotation']
            self.length = props['length']
            self.angle = props['angle']
            self.representation = props['representation']
            if self.bond_type == 'AROMATIC':
                self.is_aromatic = True
        else:
            # Default to single bond
            self.electron_pairs = 1
            self.rotation_allowed = True
            self.length = 1.54
            self.angle = 109.5
            self.representation = '─'
            
    def is_rotatable(self):
        """Check if the bond allows rotation"""
        return self.rotation_allowed
        
    def get_bond_order(self):
        """Get the bond order"""
        if self.bond_type == 'SINGLE':
            return 1
        elif self.bond_type == 'DOUBLE':
            return 2
        elif self.bond_type == 'TRIPLE':
            return 3
        elif self.bond_type == 'AROMATIC':
            return 1.5
        else:
            return 1  # Default
            
    def __str__(self):
        return f"ChemicalBond({self.atom1}={self.representation}={self.atom2})"
        
    def __repr__(self):
        return self.__str__()