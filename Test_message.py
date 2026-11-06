from PyQt5 import QtWidgets, QtCore, QtGui

class CustomMessageBox(QtWidgets.QDialog):
    
    def __init__(self, parent, title, text, icon_type="info"):
        super().__init__(parent, QtCore.Qt.FramelessWindowHint)
        self.setModal(True)
        self.setWindowTitle(title)
        
        self.setFixedSize(400, 200)
        
        self.setStyleSheet("""
            QDialog {
                background-color: transparent;
                border:3px solid rgba(218, 231, 237, 50);
            }
        """)
            
        layout = QtWidgets.QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(25, 25, 25, 25)
        

        title_label = QtWidgets.QLabel(title)
        title_label.setStyleSheet("""
            font-family: Consolas;
            font-size: 20px;
            font-weight: bold;
            color: rgb(218, 231, 237);
            padding: 5px;
            border-top: 3px solid rgb(218, 231, 237);
            background-color: transparent;
        """)
        title_label.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(title_label)
        
        # Иконка (по центру)
        icon_label = QtWidgets.QLabel()
        icon_label.setAlignment(QtCore.Qt.AlignCenter)
        icon_label.setFixedSize(50, 50)
        
        icon_text = "❌" if icon_type == "error" else "⚠️" if icon_type == "warning" else "✅" if icon_type == "success" else "ℹ️"
        icon_color = "#e74c3c" if icon_type == "error" else "#f39c12" if icon_type == "warning" else "#2ecc71" if icon_type == "success" else "#3498db"
        
        icon_label.setText(icon_text)
        icon_label.setStyleSheet(f"""
            font-size: 40px; 
            color: {icon_color}; 
            background-color: transparent;
        """)
        layout.addWidget(icon_label, 0, QtCore.Qt.AlignCenter)  # явное центрирование
        
        # Текст сообщения
        msg_label = QtWidgets.QLabel(text)
        msg_label.setStyleSheet("""
            font-family: Consolas;
            font-size: 13px;
            color: #ecf0f1;
            padding: 10px;
            background-color: transparent;
        """)
        msg_label.setAlignment(QtCore.Qt.AlignCenter)
        msg_label.setWordWrap(True)
        layout.addWidget(msg_label)
        
        # Кнопка OK (белая)
        ok_btn = QtWidgets.QPushButton("OK")
        ok_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #2c3e50;
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                padding: 8px 25px;
                font-family: Consolas;
                font-size: 13px;
                font-weight: bold;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #ecf0f1;
            }
            QPushButton:pressed {
                background-color: #bdc3c7;
            }
        """)
        ok_btn.clicked.connect(self.accept)
        
        btn_layout = QtWidgets.QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(ok_btn)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)
        
        # Для перемещения окна
        self.drag_pos = None
    
    def mousePressEvent(self, event):
        if event.button() == QtCore.Qt.LeftButton:
            self.drag_pos = event.globalPos()
        super().mousePressEvent(event)
    
    def mouseMoveEvent(self, event):
        if event.buttons() == QtCore.Qt.LeftButton and self.drag_pos:
            delta = event.globalPos() - self.drag_pos
            self.move(self.pos() + delta)
            self.drag_pos = event.globalPos()
        super().mouseMoveEvent(event)
    
    def mouseReleaseEvent(self, event):
        self.drag_pos = None
        super().mouseReleaseEvent(event)
    
    @staticmethod
    def error(parent, text):
        dialog = CustomMessageBox(parent, "Ошибка", text, "error")
        return dialog.exec_()
    
    @staticmethod
    def warning(parent, text):
        dialog = CustomMessageBox(parent, "Предупреждение", text, "warning")
        return dialog.exec_()
    
    @staticmethod
    def info(parent, text):
        dialog = CustomMessageBox(parent, "Информация", text, "info")
        return dialog.exec_()
    
    @staticmethod
    def success(parent, text):
        dialog = CustomMessageBox(parent, "Успех", text, "success")
        return dialog.exec_()
    
    @staticmethod
    def question(parent, text):
        dialog = QtWidgets.QDialog(parent, QtCore.Qt.FramelessWindowHint)
        dialog.setModal(True)
        dialog.setWindowTitle("Подтверждение")
        dialog.setFixedSize(420, 220)
        dialog.setStyleSheet("""
            QDialog {
                background-color: transparent;
                border:3px solid rgba(218, 231, 237, 50);
            }
        """)
        
        layout = QtWidgets.QVBoxLayout(dialog)
        layout.setSpacing(15)
        layout.setContentsMargins(25, 25, 25, 25)
        
        # Иконка вопроса
        icon_label = QtWidgets.QLabel("❓")
        icon_label.setAlignment(QtCore.Qt.AlignCenter)
        icon_label.setStyleSheet("font-size: 40px; color: #f39c12; background-color: transparent;")
        layout.addWidget(icon_label)
        
        # Текст
        msg_label = QtWidgets.QLabel(text)
        msg_label.setStyleSheet("""
            font-family: Consolas;
            font-size: 13px;
            color: #ecf0f1;
            padding: 10px;
            background-color: transparent;
        """)
        msg_label.setAlignment(QtCore.Qt.AlignCenter)
        msg_label.setWordWrap(True)
        layout.addWidget(msg_label)
        
        # Кнопки
        btn_layout = QtWidgets.QHBoxLayout()
        btn_layout.addStretch()
        
        yes_btn = QtWidgets.QPushButton("Да")
        yes_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #2c3e50;
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                padding: 8px 25px;
                font-family: Consolas;
                font-size: 13px;
                font-weight: bold;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #ecf0f1;
            }
        """)
        
        no_btn = QtWidgets.QPushButton("Нет")
        no_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #2c3e50;
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                padding: 8px 25px;
                font-family: Consolas;
                font-size: 13px;
                font-weight: bold;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #ecf0f1;
            }
        """)
        
        btn_layout.addWidget(yes_btn)
        btn_layout.addSpacing(20)
        btn_layout.addWidget(no_btn)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)
        
        # Перемещение окна
        drag_pos = None
        
        def mousePressEvent(event):
            nonlocal drag_pos
            if event.button() == QtCore.Qt.LeftButton:
                drag_pos = event.globalPos()
        
        def mouseMoveEvent(event):
            nonlocal drag_pos
            if event.buttons() == QtCore.Qt.LeftButton and drag_pos:
                delta = event.globalPos() - drag_pos
                dialog.move(dialog.pos() + delta)
                drag_pos = event.globalPos()
        
        def mouseReleaseEvent(event):
            nonlocal drag_pos
            drag_pos = None
        
        dialog.mousePressEvent = mousePressEvent
        dialog.mouseMoveEvent = mouseMoveEvent
        dialog.mouseReleaseEvent = mouseReleaseEvent
        
        result = [False]
        yes_btn.clicked.connect(lambda: [result.__setitem__(0, True), dialog.accept()])
        no_btn.clicked.connect(lambda: [result.__setitem__(0, False), dialog.accept()])
        
        dialog.exec_()
        return result[0]