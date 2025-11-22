#!/usr/bin/env python3
"""
ChemMatrix - Advanced Chemical Application
Main entry point
"""

import sys
import os
from pathlib import Path

# Add path to modules
sys.path.append(str(Path(__file__).parent / "src"))

from src.presentation.main_window import ChemMatrixMainWindow
from src.application.app_core import ApplicationCore

def main():
    """Main application function"""
    try:
        # Initialize application core
        app_core = ApplicationCore()
        
        # Create main window
        app = ChemMatrixMainWindow(app_core)
        
        # Run application
        app.run()
        
    except Exception as e:
        print(f"Application startup error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()