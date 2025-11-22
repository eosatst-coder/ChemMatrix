"""
ChemMatrix Logo and Visual Identity System
"""


class ChemMatrixLogo:
    def __init__(self):
        self.colors = {
            'primary': '#0078D4',      # Windows blue
            'secondary': '#00BCF2',    # Light blue
            'accent': '#107C10',       # Chemical green
            'background': '#1E1E1E'    # Dark background
        }
        
        self.elements = {
            'flask': '🧪',            # Chemistry symbol
            'molecule': '⚛️',         # Molecule symbol
            'formula': '📊'           # Formula symbol
        }
    
    def generate_app_icon(self):
        """Create application icon"""
        icon_design = {
            'central_element': self.elements['flask'],
            'background_shape': 'rounded_square',
            'color_scheme': 'dark_blue_gradient',
            'molecular_pattern': 'hexagonal_grid'
        }
        return self.render_icon(icon_design)
    
    def render_icon(self, icon_design):
        """Render the icon based on design specifications"""
        # In a real implementation, this would create an actual image
        # For now, we return a description of the icon
        return {
            'symbol': icon_design['central_element'],
            'shape': icon_design['background_shape'],
            'colors': [self.colors['primary'], self.colors['secondary']],
            'pattern': icon_design['molecular_pattern'],
            'description': f"ChemMatrix icon with {icon_design['central_element']} symbol"
        }


class BrandIdentity:
    def __init__(self):
        self.logo = ChemMatrixLogo()
        self.setup_brand_assets()
        
    def setup_brand_assets(self):
        """Setup brand assets"""
        self.assets = {
            'app_icon': self.logo.generate_app_icon(),
            'taskbar_icon': self.create_taskbar_icon(),
            'file_association_icon': self.create_file_icon(),
            'splash_screen': self.create_splash_screen()
        }
        
    def create_taskbar_icon(self):
        """Create taskbar icon"""
        return {
            'size': '16x16',
            'colors': [self.logo.colors['primary'], self.logo.colors['accent']],
            'symbol': self.logo.elements['flask']
        }
    
    def create_file_icon(self):
        """Create file association icon"""
        return {
            'size': '32x32',
            'colors': [self.logo.colors['secondary'], self.logo.colors['background']],
            'symbol': self.logo.elements['molecule']
        }
    
    def create_splash_screen(self):
        """Welcome screen"""
        return {
            'logo': self.assets['app_icon'],
            'app_name': 'ChemMatrix',
            'tagline': 'Advanced Chemical Editor',
            'version': '1.0.0',
            'loading_animation': 'molecular_rotation',
            'background': self.logo.colors['background']
        }