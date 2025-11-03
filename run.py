# run.py
import sys
import os
from pathlib import Path

# Add src directory to Python path
sys.path.insert(0, str(Path(__file__).parent / "src"))

try:
    from PyQt5.QtWidgets import QApplication
    from src.core.app_core import AppCore  # Correct import path
    from src.gui.main_window import MainWindow

    print("✅ All dependencies loaded successfully!")

    app = QApplication(sys.argv)
    app_core = AppCore()
    window = MainWindow(app_core)
    window.show()
    print("🚀 Application window opened. Waiting for user input...")
    sys.exit(app.exec_())

except ImportError as e:
    print("❌ Import Error:", e)
    print("🔍 Detailed traceback:")
    import traceback
    traceback.print_exc()

except Exception as e:
    print("💥 General Error:", e)
    import traceback
    traceback.print_exc()

# Prevent terminal from closing immediately
input("Press Enter to exit...")