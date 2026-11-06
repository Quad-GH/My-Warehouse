from PyQt5 import QtWidgets, QtCore
from Test_dialog_ui import Ui_Dialog_window
from Database import session_maker
from CSS import MessageBox
from Models import GoodModel, WarehouseModel, MovementModel


class Universal_Dialog(QtWidgets.QDialog):
    

    MODE_ADD_GOOD = 1
    MODE_EDIT_GOOD = 2
    MODE_ADD_WAREHOUSE = 3
    MODE_EDIT_WAREHOUSE = 4
    MODE_ADD_MOVEMENT = 5
    
    
    def __init__(self, mode, parent=None, edit_data=None):
        super().__init__(parent, QtCore.Qt.FramelessWindowHint)
        self.main_window = parent
        self.ui = Ui_Dialog_window()
        self.ui.setupUi(self)
        self.mode = mode
        self.edit_data = edit_data
        
        if parent:
            self.setStyleSheet(parent.styleSheet())
        
        self.setup_for_mode()
        self.setup_connections()
        
        if mode in [self.MODE_ADD_MOVEMENT]:
            from datetime import datetime
            self.ui.Movement_date_edit.setText(datetime.now().strftime("%d.%m.%Y %H:%M"))
            self.load_comboboxes()
        
        if edit_data:
            self.load_data_for_edit()


    def setup_for_mode(self):

        form_titles = {
            self.MODE_ADD_GOOD: "Добавить товар",
            self.MODE_EDIT_GOOD: "Редактировать товар",
            self.MODE_ADD_WAREHOUSE: "Добавить склад",
            self.MODE_EDIT_WAREHOUSE: "Редактировать склад",
            self.MODE_ADD_MOVEMENT: "Добавить движение"
        }

        if self.mode in [self.MODE_ADD_GOOD, self.MODE_EDIT_GOOD]:
            self.ui.Goods_lbl.setText(form_titles.get(self.mode, "Работа с данными"))
            self.ui.Goods_lbl.setAlignment(QtCore.Qt.AlignCenter)
        elif self.mode in [self.MODE_ADD_WAREHOUSE, self.MODE_EDIT_WAREHOUSE]:
            self.ui.Warehouse_lbl.setText(form_titles.get(self.mode, "Работа с данными"))
            self.ui.Warehouse_lbl.setAlignment(QtCore.Qt.AlignCenter)
        elif self.mode == self.MODE_ADD_MOVEMENT:
            self.ui.Movement_lbl.setText(form_titles.get(self.mode, "Работа с данными"))
            self.ui.Movement_lbl.setAlignment(QtCore.Qt.AlignCenter)
    
        pages = {
            self.MODE_ADD_GOOD: 0,
            self.MODE_EDIT_GOOD: 0,
            self.MODE_ADD_WAREHOUSE: 1,
            self.MODE_EDIT_WAREHOUSE: 1,
            self.MODE_ADD_MOVEMENT: 2
        }
        self.ui.Dialog_container_frame.setCurrentIndex(pages.get(self.mode, 0))
        
        if self.mode == self.MODE_EDIT_GOOD:
            self.ui.Goods_OK_btn.setText("Сохранить")
        else:
            self.ui.Goods_OK_btn.setText("OK")
        
        if self.mode == self.MODE_EDIT_WAREHOUSE:
            self.ui.Warehouse_OK_btn.setText("Сохранить")
        else:
            self.ui.Warehouse_OK_btn.setText("OK")
        
        if self.mode == self.MODE_ADD_MOVEMENT:
            self.ui.Movement_OK_btn.setText("Создать")
        else:
            self.ui.Movement_OK_btn.setText("OK")


    def setup_connections(self):
        self.ui.Goods_OK_btn.clicked.connect(self.accept)
        self.ui.Goods_NO_btn.clicked.connect(self.reject)
        
        self.ui.Warehouse_OK_btn.clicked.connect(self.accept)
        self.ui.Warehouse_NO_btn.clicked.connect(self.reject)
        
        self.ui.Movement_OK_btn.clicked.connect(self.accept)
        self.ui.Movement_NO_btn.clicked.connect(self.reject)

        if self.mode in [self.MODE_ADD_GOOD, self.MODE_EDIT_GOOD]:
            self.ui.Price_Edit.textChanged.connect(self.calculate_selling_price)


    def calculate_selling_price(self):
        try:
            price_text = self.ui.Price_Edit.text()
            if price_text:
                price = float(price_text)
                selling_price = price * 1.15
                self.ui.Selling_price_Edit.setText(f"{selling_price:.2f}")
        except ValueError:
            self.ui.Selling_price_Edit.setText("")


    def load_comboboxes(self):
        with session_maker() as session:   
            goods = session.query(GoodModel).all()
            self.ui.Movement_good_combo.clear()
            for good in goods:
                self.ui.Movement_good_combo.addItem(f"{good.name} ({good.article})", good.id)
        
            warehouses = session.query(WarehouseModel).all()
            self.ui.Movement_warehouse_combo.clear()
            for wh in warehouses:
                self.ui.Movement_warehouse_combo.addItem(wh.name, wh.id)


    def load_data_for_edit(self):
        if self.mode == self.MODE_EDIT_GOOD:
            self.ui.Article_Edit.setText(self.edit_data['article'])
            self.ui.Name_Edit.setText(self.edit_data['name'])
            self.ui.Type_Edit.setText(self.edit_data['type'])
            self.ui.Price_Edit.setText(str(self.edit_data['price']))
            self.ui.Selling_price_Edit.setText(f"{self.edit_data['selling_price']:.2f}")
        
        elif self.mode == self.MODE_EDIT_WAREHOUSE:
            self.ui.Warehouse_name_Edit.setText(self.edit_data['name'])
            self.ui.Warehouse_location_Edit.setText(self.edit_data['location'])
            self.ui.Warehouse_phone_Edit.setText(self.edit_data['phone'])


    def get_data(self):
        if self.mode in [self.MODE_ADD_GOOD, self.MODE_EDIT_GOOD]:
            try:
                price = float(self.ui.Price_Edit.text())
            except ValueError:
                price = 0
            
            try:
                selling_price = float(self.ui.Selling_price_Edit.text())
            except ValueError:
                selling_price = price * 1.15
            
            result = {
                'article': self.ui.Article_Edit.text().strip(),
                'name': self.ui.Name_Edit.text().strip(),
                'type': self.ui.Type_Edit.text().strip(),
                'price': price,
                'selling_price': selling_price
            }
            print(f"  результат: {result}")
            return result

        elif self.mode in [self.MODE_ADD_WAREHOUSE, self.MODE_EDIT_WAREHOUSE]:
            return{
                'name': self.ui.Warehouse_name_Edit.text().strip(),
                'location': self.ui.Warehouse_location_Edit.text().strip(),
                'phone': self.ui.Warehouse_phone_Edit.text().strip()
            }
        
        elif self.mode == self.MODE_ADD_MOVEMENT:
            return {
                'good_id': self.ui.Movement_good_combo.currentData(),
                'good_name': self.ui.Movement_good_combo.currentText(),
                'warehouse_id': self.ui.Movement_warehouse_combo.currentData(),
                'movement_type': 'income' if self.ui.Movement_type_combo.currentIndex() == 0 else 'outcome',
                'quantity': self.ui.Movement_quantity_spin.value(),
                'document': self.ui.Movement_document_edit.text().strip(),
                'date': self.ui.Movement_date_edit.text().strip()
            }
        return None
    

    def show_error(self, message):
        parent = self.main_window if self.main_window else self
    
        MessageBox.error(self, "Ошибка", message)
    
    
    def validate(self):
        data = self.get_data()
        print(f"validate: data = {data}")
        if not data:
            print("Нет данных!")
            return False
        
        if self.mode in [self.MODE_ADD_GOOD, self.MODE_EDIT_GOOD]:
            print("Проверка товара...")
            if not data.get('article'):
                print("Ошибка: артикул пуст")
                self.show_error("Артикул не может быть пустым!")
                return False
            if not data.get('name'):
                print("Ошибка: название пусто")
                self.show_error("Название не может быть пустым!")
                return False
            if not data.get('type'):
                print("Ошибка: тип пуст")
                self.show_error("Тип не может быть пустым!")
                return False
            if data.get('price', 0) <= 0:
                print(f"Ошибка: цена = {data.get('price')}")
                self.show_error("Цена должна быть больше 0!")
                return False
            print("Проверка товара пройдена")
            return True
        
        elif self.mode in [self.MODE_ADD_WAREHOUSE, self.MODE_EDIT_WAREHOUSE]:
            if not data['name']:
                self.show_error("Название склада не может быть пустым!")
                return False
            return True
        
        elif self.mode == self.MODE_ADD_MOVEMENT:
            if data['quantity'] <= 0:
                self.show_error("Количество должно быть больше 0!")
                return False
            if not data['document']:
                self.show_error("Номер документа не может быть пустым!")
                return False
            return True
    

    def accept(self):
        print(f"accept() вызван, mode={self.mode}")
        if self.validate():
            print("validate вернул True")
            super().accept()
        else:
            print("validate вернул False")
    
