import sys
import os

from PyQt6.QtWidgets import QApplication
try:
    from TW3L1RRZ import TW3L1RRZ 
except ImportError as e:
    print(e)
    sys.exit(1)

def main():
    app = QApplication(sys.argv)
    login_window = TW3L1RRZ()
    login_window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()