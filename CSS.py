from PyQt5 import QtWidgets
from Test_message import CustomMessageBox
from utils import resource_path


def setup_table_alignment(ui):
    ui.Goods_table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
    ui.Goods_table.verticalHeader().setDefaultSectionSize(60)
    ui.Warehouse_table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
    ui.Warehouse_table.verticalHeader().setDefaultSectionSize(60)
    ui.Movements_table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
    ui.Movements_table.verticalHeader().setDefaultSectionSize(60)


class MessageBox:
    
    @staticmethod
    def info(parent, title, text):
        return CustomMessageBox.info(parent, text)
    
    @staticmethod
    def warning(parent, title, text):
        return CustomMessageBox.warning(parent, text)
    
    @staticmethod
    def error(parent, title, text):
        return CustomMessageBox.error(parent, text)
    
    @staticmethod
    def success(parent, title, text):
        return CustomMessageBox.success(parent, text)
    
    @staticmethod
    def question(parent, title, text):
        return CustomMessageBox.question(parent, text)


def APP_CSS_load(app):
    app.setStyleSheet("""
        QToolTip {
            font-family: consolas;
            font-size: 20px;
            color: rgb(218, 231, 237);
            background-color: rgba(0, 0, 0, 0);
            border: 3px solid rgb(218, 231, 237);
            border-radius: 5px;
        }
    """)
    

def UI_CSS_load(ui):
    ui.Greetings_btn.setStyleSheet("""
        QPushButton{
            background-color: rgba(0, 0, 0, 80);
            color: rgb(218, 231, 237);
            border:3px solid rgb(218, 231, 237);
            border-radius: 5px;
            selection-color: rgb(50, 54, 56);
            selection-background-color: rgb(216, 230, 237);
            padding: 5px
        }
        QPushButton:hover{
            background-color: rgba(216, 230, 237, 30);
        }
        """)
    
    
    ui.Settings_btn.setStyleSheet("""
        QPushButton{
            background-color: rgba(0, 0, 0, 80);
            color: rgb(218, 231, 237);
            border:3px solid rgb(218, 231, 237);
            border-radius: 5px;
            selection-color: rgb(50, 54, 56);
            selection-background-color: rgb(216, 230, 237);
            padding: 5px
        }
        QPushButton:hover{
            background-color: rgba(216, 230, 237, 30);
        }
        """)
    
    
    ui.Goods_btn.setStyleSheet("""
        QPushButton{
            background-color: rgba(0, 0, 0, 80);
            color: rgb(218, 231, 237);
            border:3px solid rgb(218, 231, 237);
            border-radius: 5px;
            selection-color: rgb(50, 54, 56);
            selection-background-color: rgb(216, 230, 237);
            padding: 5px
        }
        QPushButton:hover{
            background-color: rgba(216, 230, 237, 30);
        }
        """)
    

    ui.Warehouse_btn.setStyleSheet("""
        QPushButton{
            background-color: rgba(0, 0, 0, 80);
            color: rgb(218, 231, 237);
            border:3px solid rgb(218, 231, 237);
            border-radius: 5px;
            selection-color: rgb(50, 54, 56);
            selection-background-color: rgb(216, 230, 237);
            padding: 5px
        }
        QPushButton:hover{
            background-color: rgba(216, 230, 237, 30);
        }
        """)
    

    ui.Movements_btn.setStyleSheet("""
        QPushButton{
            background-color: rgba(0, 0, 0, 80);
            color: rgb(218, 231, 237);
            border:3px solid rgb(218, 231, 237);
            border-radius: 5px;
            selection-color: rgb(50, 54, 56);
            selection-background-color: rgb(216, 230, 237);
            padding: 5px
        }
        QPushButton:hover{
            background-color: rgba(216, 230, 237, 30);
        }
        """)
    
      
    ui.Exit_btn.setStyleSheet("""
        QPushButton {
            background-color: rgba(0, 0, 0, 80);
            color: rgb(218, 231, 237);
            border:3px solid rgb(218, 231, 237);
            border-radius: 5px;
            padding: 5px
        }
        QPushButton:hover {
            color: rgb(0, 0, 0);
            background-color: rgb(125, 14, 14)
        }
        """)  


    icon_path = resource_path("Icons/opn_1.png")
    icon_path_css = icon_path.replace("\\", "/")

    ui.Fullscreen_opn.setStyleSheet(f"""
        QCheckBox{{
            color: rgb(218, 231, 237);
            background-color: none;
            border: none;
            margin: 10px;
        }}
        QCheckBox::indicator:unchecked{{
            background-color: rgba(0, 0, 0, 100);
            border: 3px solid rgb(218, 231, 237);
            border-radius: 5px;
            width: 36px;
            height: 36px;
        }}
        QCheckBox::indicator:unchecked:hover{{
            background-color: rgba(216, 230, 237, 30);
        }}                           
        QCheckBox::indicator:checked{{
            background-color: rgba(0, 0, 0, 100);
            border: 3px solid rgb(218, 231, 237);
            border-radius: 5px;
            width: 36px;
            height: 36px;
            image: url("{icon_path_css}");
        }}
        QCheckBox::indicator:checked:hover{{
            background-color: rgba(216, 230, 237, 30);
        }}
    """)
