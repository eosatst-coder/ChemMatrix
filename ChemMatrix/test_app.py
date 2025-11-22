"""
Test script for ChemMatrix Application
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

def test_imports():
    """Test that all modules can be imported"""
    print("Testing module imports...")
    
    try:
        from ChemMatrix.src.presentation.main_window import ChemMatrixMainWindow
        print("✓ Main window imported successfully")
    except Exception as e:
        print(f"✗ Failed to import main window: {e}")
        
    try:
        from ChemMatrix.src.application.app_core import ApplicationCore
        print("✓ Application core imported successfully")
    except Exception as e:
        print(f"✗ Failed to import application core: {e}")
        
    try:
        from ChemMatrix.src.domain.chemical_compound import ChemicalCompound
        print("✓ Chemical compound imported successfully")
    except Exception as e:
        print(f"✗ Failed to import chemical compound: {e}")
        
    try:
        from ChemMatrix.src.infrastructure.rdkit_engine import RDKitEngine
        print("✓ RDKit engine imported successfully")
    except Exception as e:
        print(f"✗ Failed to import RDKit engine: {e}")
        
    try:
        from ChemMatrix.src.presentation.logo import BrandIdentity
        print("✓ Brand identity imported successfully")
    except Exception as e:
        print(f"✗ Failed to import brand identity: {e}")

def test_logo_system():
    """Test the logo and branding system"""
    print("\nTesting logo and branding system...")
    
    try:
        from ChemMatrix.src.presentation.logo import BrandIdentity
        brand = BrandIdentity()
        
        print(f"✓ App icon: {brand.assets['app_icon']}")
        print(f"✓ Taskbar icon: {brand.assets['taskbar_icon']}")
        print(f"✓ Splash screen: {brand.assets['splash_screen']}")
        print("✓ Logo system working correctly")
    except Exception as e:
        print(f"✗ Logo system test failed: {e}")

def test_structure_renderer():
    """Test the structure rendering system"""
    print("\nTesting structure rendering system...")
    
    try:
        from ChemMatrix.src.infrastructure.structure_renderer import AdvancedStructureRenderer
        from ChemMatrix.src.domain.chemical_compound import ChemicalCompound
        
        renderer = AdvancedStructureRenderer()
        compound = ChemicalCompound(name="Test", formula="H2O")
        
        result = renderer.render_2d_structural_formula(compound)
        print(f"✓ Structure rendered: {result}")
        print("✓ Structure rendering system working")
    except Exception as e:
        print(f"✗ Structure rendering test failed: {e}")

def test_application_core():
    """Test the application core functionality"""
    print("\nTesting application core...")
    
    try:
        from ChemMatrix.src.application.app_core import ApplicationCore
        from ChemMatrix.src.domain.chemical_compound import ChemicalCompound
        
        app_core = ApplicationCore()
        print(f"✓ Application core initialized with theme: {app_core.get_theme()}")
        
        # Create a test compound
        compound = ChemicalCompound(name="Water", formula="H2O")
        print(f"✓ Test compound created: {compound}")
        
        print("✓ Application core working correctly")
    except Exception as e:
        print(f"✗ Application core test failed: {e}")

if __name__ == "__main__":
    print("Running ChemMatrix Application Tests\n")
    
    test_imports()
    test_logo_system()
    test_structure_renderer()
    test_application_core()
    
    print("\nAll tests completed!")