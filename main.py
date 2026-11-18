from PyQt5 import QtWinExtras, QtWidgets,QtGui
from Test_ui import Ui_Window
from Logic import logic_load
from Database import create_tables
from CSS import UI_CSS_load, setup_table_alignment, APP_CSS_load
from utils import get_icon_path
import os


create_tables()


def main():
    QtWinExtras.QtWin.setCurrentProcessExplicitAppUserModelID('Anything_will_work')

    import sys
    app = QtWidgets.QApplication(sys.argv)
    APP_CSS_load(app)

    Window = QtWidgets.QMainWindow()
    ui = Ui_Window()
    ui.setupUi(Window)

    icon_path = get_icon_path("eye.png")
    app_icon = QtGui.QIcon(icon_path)
    app.setWindowIcon(app_icon)
    if os.path.exists(icon_path):
        Window.setWindowIcon(QtGui.QIcon(icon_path))
    

    logic_load(Window, ui)
    setup_table_alignment(ui)
    UI_CSS_load(ui)
    
    sys.exit(app.exec_())
    

if __name__ == "__main__":
    main()