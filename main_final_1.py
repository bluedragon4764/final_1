# Form implementation generated from reading ui file 'untitled1.ui'
#
# Created by: PyQt6 UI code generator 6.10.0
from PyQt6.QtWidgets import *
from logic import *
from gui_final_1 import *

def main():
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()


if __name__ == '__main__':
    main()