"""
RDKit Engine for ChemMatrix - Handles molecular processing
"""
try:
    from rdkit import Chem
    from rdkit.Chem import AllChem, Draw
    RDKit_AVAILABLE = True
except ImportError:
    RDKit_AVAILABLE = False
    print("RDKit not available. Some features will be limited.")


class RDKitEngine:
    def __init__(self):
        if not RDKit_AVAILABLE:
            print("Warning: RDKit is not installed. Using basic functionality only.")
        self.is_available = RDKit_AVAILABLE
        
    def analyze_structure(self, compound_data):
        """Analyze molecular structure using RDKit"""
        if not self.is_available:
            # Return a basic structure if RDKit is not available
            return self._create_basic_structure(compound_data)
            
        # Parse the compound data (SMILES, MOL, etc.)
        mol = None
        if isinstance(compound_data, str):
            # Try to parse as SMILES
            mol = Chem.MolFromSmiles(compound_data)
            if mol is None:
                # Try to parse as MOL block
                mol = Chem.MolFromMolBlock(compound_data)
                
        elif hasattr(compound_data, 'mol'):
            mol = compound_data.mol
            
        if mol is None:
            raise ValueError("Could not parse molecular structure")
            
        return mol
        
    def generate_2d_coordinates(self, mol):
        """Generate 2D coordinates for the molecule"""
        if not self.is_available:
            return {}
            
        # Generate 2D coordinates
        AllChem.Compute2DCoords(mol)
        
        # Extract coordinates
        conf = mol.GetConformer()
        coords = {}
        for i, atom in enumerate(mol.GetAtoms()):
            pos = conf.GetAtomPosition(i)
            coords[atom.GetIdx()] = (pos.x, pos.y)
            
        return coords
        
    def detect_stereochemistry(self, mol):
        """Detect stereochemistry in the molecule"""
        if not self.is_available:
            return {}
            
        stereo_info = {}
        
        # Detect chiral centers
        chiral_centers = AllChem.FindMolChiralCenters(mol)
        stereo_info['chiral_centers'] = chiral_centers
        
        # Detect stereo bonds
        stereo_bonds = []
        for bond in mol.GetBonds():
            stereo = bond.GetStereo()
            if stereo != Chem.rdchem.BondStereo.STEREONONE:
                stereo_bonds.append({
                    'bond_idx': bond.GetIdx(),
                    'stereo_type': stereo,
                    'atoms': (bond.GetBeginAtomIdx(), bond.GetEndAtomIdx())
                })
                
        stereo_info['stereo_bonds'] = stereo_bonds
        
        return stereo_info
        
    def _create_basic_structure(self, compound_data):
        """Create a basic structure when RDKit is not available"""
        # This is a fallback when RDKit is not available
        return {"type": "basic_structure", "data": compound_data}