import json
import os
from PyQt5 import QtCore, QtWidgets, QtGui
from CRUD import *
from Models import *
from CSS import MessageBox
from Dialog_logic import Universal_Dialog
from Database import session_maker


def logic_load(window, ui):
    
    # ========== ЗАГРУЗКА НАСТРОЕК ==========
    if os.path.exists("Settings.json"):
        try:
            with open("Settings.json", "r", encoding="utf-8") as f:
                settings = json.load(f)
                ui.Fullscreen_opn.setChecked(settings.get("fullscreen", False))
        except:
            pass


    def screenmode_check(state):
        if state == QtCore.Qt.Checked:
            window.showFullScreen()
        else:
            window.showMaximized()
        with open("Settings.json", 'w') as f:
            json.dump({"fullscreen": bool(state)}, f)


    if ui.Fullscreen_opn.isChecked():
        window.showFullScreen()
    else:
        window.showMaximized()


    # ========== ФУНКЦИИ ДЛЯ ТАБЛИЦЫ ТОВАРОВ ==========
    
    def goods_table_update():
        with session_maker() as session:
            goods = session.query(GoodModel).all()
            ui.Goods_table.setRowCount(len(goods))

            for row, good in enumerate(goods):
                ID = QtWidgets.QTableWidgetItem(str(good.id))
                ID.setToolTip(str(good.id))
                ID.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Goods_table.setItem(row, 0, ID)

                ARTICLE = QtWidgets.QTableWidgetItem(good.article)
                ARTICLE.setToolTip(good.article)
                ARTICLE.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Goods_table.setItem(row, 1, ARTICLE)

                NAME = QtWidgets.QTableWidgetItem(good.name)
                NAME.setToolTip(good.name)
                NAME.setTextAlignment(QtCore.Qt.AlignLeft)
                ui.Goods_table.setItem(row, 2, NAME)

                TYPE = QtWidgets.QTableWidgetItem(good.type if good.type else "")
                TYPE.setToolTip(good.type if good.type else "")
                TYPE.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Goods_table.setItem(row, 3, TYPE)

                PRICE = QtWidgets.QTableWidgetItem(f"{good.price:.2f} ₽")
                PRICE.setToolTip(f"{good.price:.2f} ₽")
                PRICE.setTextAlignment(QtCore.Qt.AlignRight)
                ui.Goods_table.setItem(row, 4, PRICE)

                SELLING_PRICE = QtWidgets.QTableWidgetItem(f"{good.selling_price:.2f} ₽")
                SELLING_PRICE.setToolTip(f"{good.selling_price:.2f} ₽")
                SELLING_PRICE.setTextAlignment(QtCore.Qt.AlignRight)
                ui.Goods_table.setItem(row, 5, SELLING_PRICE)
            
            ui.Goods_table.resizeRowsToContents()

            header = ui.Goods_table.horizontalHeader()
            for i in range(ui.Goods_table.columnCount()):
                header.setSectionResizeMode(i, QtWidgets.QHeaderView.Stretch)
            
            ui.Goods_table.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)


    def show_add_good_dialog():
        dialog = Universal_Dialog(Universal_Dialog.MODE_ADD_GOOD, window)
        
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            data = dialog.get_data()
            try:
                add_good(data['article'], data['name'], data['type'], data['price'])
                MessageBox.success(window, "Успех", f"Товар '{data['name']}' успешно добавлен!")
                goods_table_update()
            except Exception as e:
                MessageBox.error(window, "Ошибка", str(e))


    def edit_selected_good():
        selected_row = ui.Goods_table.currentRow()
        if selected_row < 0:
            MessageBox.warning(window, "Ошибка", "Выберите товар для редактирования!")
            return
        
        good_id = int(ui.Goods_table.item(selected_row, 0).text())
        with session_maker() as session:
            good = session.query(GoodModel).filter_by(id=good_id).first()
            
            if good:
                edit_data = {
                    'article': good.article,
                    'name': good.name,
                    'type': good.type,
                    'price': good.price,
                    'selling_price': good.selling_price
                }
                
                dialog = Universal_Dialog(Universal_Dialog.MODE_EDIT_GOOD, window, edit_data)
                
                if dialog.exec_() == QtWidgets.QDialog.Accepted:
                    new_data = dialog.get_data()
                    try:
                        update_good(good_id, new_data['article'], new_data['name'], 
                                new_data['type'], new_data['price'])
                        MessageBox.success(window, "Успех", f"Товар '{new_data['name']}' обновлён!")
                        goods_table_update()
                    except Exception as e:
                        MessageBox.error(window, "Ошибка", str(e))


    def delete_selected_good():
        selected_row = ui.Goods_table.currentRow()

        if selected_row < 0:
            MessageBox.warning(window, "Ошибка", "Выберите товар для удаления!")
            return
        good_id = int(ui.Goods_table.item(selected_row, 0).text())
        good_name = ui.Goods_table.item(selected_row, 2).text()

        result = MessageBox.question(window, "Подтверждение", f"Вы уверены, что хотите удалить товар '{good_name}'?")
        
        if result:
            if delete_good(good_id):
                MessageBox.success(window, "Успех", f"Товар '{good_name}' удалён!")
                goods_table_update()
            else:
                MessageBox.error(window, "Ошибка", "Не удалось удалить товар!")



    # ========== ФУНКЦИИ ДЛЯ ТАБЛИЦЫ СКЛАДОВ ==========
    
    def warehouse_table_update():
        with session_maker() as session:
            warehouses = session.query(WarehouseModel).all()
            ui.Warehouse_table.setRowCount(len(warehouses))

            for row, wh in enumerate(warehouses):
                ID = QtWidgets.QTableWidgetItem(str(wh.id))
                ID.setToolTip(str(wh.id))
                ID.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Warehouse_table.setItem(row, 0, ID)

                NAME = QtWidgets.QTableWidgetItem(wh.name)
                NAME.setToolTip(wh.name)
                NAME.setTextAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
                ui.Warehouse_table.setItem(row, 1, NAME)

                LOCATION = QtWidgets.QTableWidgetItem(wh.location if wh.location else "")
                LOCATION.setToolTip(wh.location if wh.location else "")
                LOCATION.setTextAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
                ui.Warehouse_table.setItem(row, 2, LOCATION)

                PHONE = QtWidgets.QTableWidgetItem(wh.phone if wh.phone else "")
                PHONE.setToolTip(str(wh.phone))
                PHONE.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Warehouse_table.setItem(row, 3, PHONE)
            
            ui.Warehouse_table.resizeRowsToContents()

            header = ui.Warehouse_table.horizontalHeader()
            for i in range(ui.Warehouse_table.columnCount()):
                header.setSectionResizeMode(i, QtWidgets.QHeaderView.Stretch)
            
            ui.Warehouse_table.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)



    def show_add_warehouse_dialog():
        dialog = Universal_Dialog(Universal_Dialog.MODE_ADD_WAREHOUSE, window)
        
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            data = dialog.get_data()
            try:
                new_wh = add_warehouse(data['name'], data['location'], data['phone'])
                MessageBox.success(window, "Успех", f"Склад '{data['name']}' добавлен!")
                warehouse_table_update()
            except Exception as e:
                MessageBox.error(window, "Ошибка", str(e))


    def edit_selected_warehouse():
        selected_row = ui.Warehouse_table.currentRow()
        if selected_row < 0:
            MessageBox.warning(window, "Ошибка", "Выберите склад для редактирования!")
            return
        
        wh_id = int(ui.Warehouse_table.item(selected_row, 0).text())
        with session_maker() as session:
            wh = session.query(WarehouseModel).filter_by(id=wh_id).first()
            
            if wh:
                edit_data = {
                    'name': wh.name,
                    'location': wh.location,
                    'phone': wh.phone
                }
                
                dialog = Universal_Dialog(Universal_Dialog.MODE_EDIT_WAREHOUSE, window, edit_data)
                
                if dialog.exec_() == QtWidgets.QDialog.Accepted:
                    new_data = dialog.get_data()
                    try:
                        update_warehouse(wh_id, new_data['name'], new_data['location'], new_data['phone'])
                        MessageBox.success(window, "Успех", "Склад обновлён!")
                        warehouse_table_update()
                    except Exception as e:
                        MessageBox.error(window, "Ошибка", str(e))


    def delete_selected_warehouse():
        selected_row = ui.Warehouse_table.currentRow()
        if selected_row < 0:
            MessageBox.warning(window, "Ошибка", "Выберите склад для удаления!")
            return
        
        wh_id = int(ui.Warehouse_table.item(selected_row, 0).text())
        wh_name = ui.Warehouse_table.item(selected_row, 1).text()
        
        if MessageBox.question(window, "Подтверждение", f"Вы уверены, что хотите удалить склад '{wh_name}'?"):
            if delete_warehouse(wh_id):
                MessageBox.success(window, "Успех", f"Склад '{wh_name}' удалён!")
                warehouse_table_update()
            else:
                MessageBox.error(window, "Ошибка", "Не удалось удалить склад!")


    # ========== ФУНКЦИИ ДЛЯ ТАБЛИЦЫ ДВИЖЕНИЙ ==========
    
    def movements_table_update():
        with session_maker() as session:
            movements = session.query(MovementModel).all()
            ui.Movements_table.setRowCount(len(movements))

            for row, mov in enumerate(movements):
                good = session.query(GoodModel).filter_by(id=mov.good_id).first()
                warehouse = session.query(WarehouseModel).filter_by(id=mov.warehouse_id).first()

                ID = QtWidgets.QTableWidgetItem(str(mov.id))
                ID.setToolTip(str(mov.id))
                ID.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Movements_table.setItem(row, 0, ID)

                GOOD = QtWidgets.QTableWidgetItem(good.name if good else "?")
                GOOD.setToolTip(good.name if good else "")
                ui.Movements_table.setItem(row, 1, GOOD)

                WAREHOUSE = QtWidgets.QTableWidgetItem(warehouse.name if warehouse else "?")
                WAREHOUSE.setToolTip(warehouse.name if warehouse else "")
                ui.Movements_table.setItem(row, 2, WAREHOUSE)

                TYPE_TEXT = "ПРИХОД" if mov.movement_type == 'income' else "РАСХОД"
                TYPE = QtWidgets.QTableWidgetItem(TYPE_TEXT)
                TYPE.setToolTip("ПРИХОД") if mov.movement_type == 'income' else TYPE.setToolTip("РАСХОД")
                TYPE.setTextAlignment(QtCore.Qt.AlignCenter)
                if mov.movement_type == 'income':
                    TYPE.setForeground(QtGui.QColor(46, 204, 113))
                else:
                    TYPE.setForeground(QtGui.QColor(231, 76, 60))
                ui.Movements_table.setItem(row, 3, TYPE)

                QUANTITY = QtWidgets.QTableWidgetItem(f"{mov.quantity} шт.")
                QUANTITY.setToolTip(str(mov.quantity))
                QUANTITY.setTextAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
                ui.Movements_table.setItem(row, 4, QUANTITY)

                DATE = QtWidgets.QTableWidgetItem(mov.date.strftime("%d.%m.%Y %H:%M"))
                DATE.setToolTip(str(mov.date))
                DATE.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Movements_table.setItem(row, 5, DATE)

                DOCUMENT = QtWidgets.QTableWidgetItem(mov.document)
                DOCUMENT.setToolTip(str(mov.document))
                DOCUMENT.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Movements_table.setItem(row, 6, DOCUMENT)
            
            ui.Movements_table.resizeRowsToContents()

            header = ui.Movements_table.horizontalHeader()
            for i in range(ui.Movements_table.columnCount()):
                header.setSectionResizeMode(i, QtWidgets.QHeaderView.Stretch)
            
            ui.Movements_table.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)


    def show_add_movement_dialog():
        dialog = Universal_Dialog(Universal_Dialog.MODE_ADD_MOVEMENT, window)
        
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            data = dialog.get_data()
            try:
                add_movement(
                    good_id=data['good_id'],
                    warehouse_id=data['warehouse_id'],
                    movement_type=data['movement_type'],
                    quantity=data['quantity'],
                    document=data['document'],
                    date=data.get('date')
                )
                MessageBox.success(window, "Успех", "Движение создано!")
                movements_table_update()
                goods_table_update()
            except Exception as e:
                MessageBox.error(window, "Ошибка", str(e))


    def delete_selected_movement():
        selected_row = ui.Movements_table.currentRow()
        if selected_row < 0:
            MessageBox.warning(window, "Ошибка", "Выберите движение для удаления!")
            return
        
        mov_id = int(ui.Movements_table.item(selected_row, 0).text())
        
        if MessageBox.question(window, "Подтверждение", "Вы уверены, что хотите удалить это движение?"):
            if delete_movement(mov_id):
                MessageBox.success(window, "Успех", "Движение удалено!")
                movements_table_update()
                goods_table_update()
            else:
                MessageBox.error(window, "Ошибка", "Не удалось удалить движение!")


    # ========== ПОИСК ==========

    def goods_search(text):
        """Поиск товаров по введённому тексту"""
        with session_maker() as session:
            all_goods = session.query(GoodModel).all()
            
            if not text:
                filtered_goods = all_goods
            else:
                filtered_goods = []
                for good in all_goods:
                    if (text in good.article.lower() or
                        text in good.name.lower() or
                        text in (good.type or "").lower()):
                        filtered_goods.append(good)
            
            ui.Goods_table.setRowCount(len(filtered_goods))
            
            for row, good in enumerate(filtered_goods):
                ID = QtWidgets.QTableWidgetItem(str(good.id))
                ID.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Goods_table.setItem(row, 0, ID)
                
                ARTICLE = QtWidgets.QTableWidgetItem(good.article)
                ARTICLE.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Goods_table.setItem(row, 1, ARTICLE)
                
                NAME = QtWidgets.QTableWidgetItem(good.name)
                NAME.setTextAlignment(QtCore.Qt.AlignLeft)
                ui.Goods_table.setItem(row, 2, NAME)
                
                TYPE = QtWidgets.QTableWidgetItem(good.type if good.type else "")
                TYPE.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Goods_table.setItem(row, 3, TYPE)
                
                PRICE = QtWidgets.QTableWidgetItem(f"{good.price:.2f} ₽")
                PRICE.setTextAlignment(QtCore.Qt.AlignRight)
                ui.Goods_table.setItem(row, 4, PRICE)
                
                SELLING_PRICE = QtWidgets.QTableWidgetItem(f"{good.selling_price:.2f} ₽")
                SELLING_PRICE.setTextAlignment(QtCore.Qt.AlignRight)
                ui.Goods_table.setItem(row, 5, SELLING_PRICE)
            
            header = ui.Goods_table.horizontalHeader()
            for i in range(ui.Goods_table.columnCount()):
                header.setSectionResizeMode(i, QtWidgets.QHeaderView.Stretch)


    def goods_reset():
        goods_search("")


    def warehouse_search(text):
        with session_maker() as session:
            warehouses = session.query(WarehouseModel).all()
            
            if not text:
                filtered = warehouses
            else:
                filtered = []
                for wh in warehouses:
                    if (text in wh.name.lower() or
                        text in (wh.location or "").lower() or
                        text in (wh.phone or "").lower()):
                        filtered.append(wh)
            
            ui.Warehouse_table.setRowCount(len(filtered))
            ui.Warehouse_table.setColumnCount(4)
            
            for row, wh in enumerate(filtered):
                ID = QtWidgets.QTableWidgetItem(str(wh.id))
                ID.setToolTip(str(wh.id))
                ID.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Warehouse_table.setItem(row, 0, ID)

                NAME = QtWidgets.QTableWidgetItem(wh.name)
                NAME.setToolTip(wh.name)
                NAME.setTextAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
                ui.Warehouse_table.setItem(row, 1, NAME)

                LOCATION = QtWidgets.QTableWidgetItem(wh.location if wh.location else "")
                LOCATION.setToolTip(wh.location if wh.location else "")
                LOCATION.setTextAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
                ui.Warehouse_table.setItem(row, 2, LOCATION)

                PHONE = QtWidgets.QTableWidgetItem(wh.phone if wh.phone else "")
                PHONE.setToolTip(str(wh.phone))
                PHONE.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Warehouse_table.setItem(row, 3, PHONE)
            
            ui.Warehouse_table.setHorizontalHeaderLabels(["ID", "Название", "Адрес", "Телефон"])
            
            header = ui.Warehouse_table.horizontalHeader()
            for i in range(ui.Warehouse_table.columnCount()):
                header.setSectionResizeMode(i, QtWidgets.QHeaderView.Stretch)
            
            ui.Warehouse_table.resizeRowsToContents()


    def warehouse_reset():
        warehouse_search("")


    def movements_search(text):
        with session_maker() as session:
            movements = session.query(MovementModel).all()
            
            if not text:
                filtered = movements
            else:
                filtered = []
                for mov in movements:
                    good = session.query(GoodModel).filter_by(id=mov.good_id).first()
                    warehouse = session.query(WarehouseModel).filter_by(id=mov.warehouse_id).first()
                    good_name = good.name if good else ""
                    warehouse_name = warehouse.name if warehouse else ""
                    type_text = "приход" if mov.movement_type == 'income' else "расход"
                    
                    if (text in good_name.lower() or
                        text in warehouse_name.lower() or
                        text in type_text or
                        text in str(mov.quantity) or
                        text in mov.document.lower()):
                        filtered.append(mov)
            
            ui.Movements_table.setRowCount(len(filtered))
            
            for row, mov in enumerate(filtered):
                good = session.query(GoodModel).filter_by(id=mov.good_id).first()
                warehouse = session.query(WarehouseModel).filter_by(id=mov.warehouse_id).first()
                
                ID = QtWidgets.QTableWidgetItem(str(mov.id))
                ID.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Movements_table.setItem(row, 0, ID)
                
                GOOD = QtWidgets.QTableWidgetItem(good.name if good else "?")
                ui.Movements_table.setItem(row, 1, GOOD)
                
                WAREHOUSE = QtWidgets.QTableWidgetItem(warehouse.name if warehouse else "?")
                ui.Movements_table.setItem(row, 2, WAREHOUSE)
                
                TYPE_TEXT = "ПРИХОД" if mov.movement_type == 'income' else "РАСХОД"
                TYPE = QtWidgets.QTableWidgetItem(TYPE_TEXT)
                TYPE.setTextAlignment(QtCore.Qt.AlignCenter)
                if mov.movement_type == 'income':
                    TYPE.setForeground(QtGui.QColor(46, 204, 113))
                else:
                    TYPE.setForeground(QtGui.QColor(231, 76, 60))
                ui.Movements_table.setItem(row, 3, TYPE)
                
                QUANTITY = QtWidgets.QTableWidgetItem(f"{mov.quantity} шт.")
                QUANTITY.setTextAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
                ui.Movements_table.setItem(row, 4, QUANTITY)
                
                DATE = QtWidgets.QTableWidgetItem(mov.date.strftime("%d.%m.%Y %H:%M"))
                DATE.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Movements_table.setItem(row, 5, DATE)
                
                DOCUMENT = QtWidgets.QTableWidgetItem(mov.document)
                DOCUMENT.setTextAlignment(QtCore.Qt.AlignCenter)
                ui.Movements_table.setItem(row, 6, DOCUMENT)
            
            header = ui.Movements_table.horizontalHeader()
            for i in range(ui.Movements_table.columnCount()):
                header.setSectionResizeMode(i, QtWidgets.QHeaderView.Stretch)


    def movements_reset():
        movements_search("")


    # ========== НАСТРОЙКА ПОИСКА ==========

    def setup_inline_search(button, search_func, reset_func):
        parent_widget = button.parent()
        

        search_edit = QtWidgets.QLineEdit(parent_widget)
        search_edit.setPlaceholderText("Поиск...")
        search_edit.setStyleSheet("""
            QLineEdit {
                background-color: rgba(0, 0, 0, 80);
                color: rgb(218, 231, 237);
                border: 2px solid rgb(87, 87, 87);
                border-radius: 6px;
                padding: 6px 10px;
                font-family: Consolas;
                font-size: 16px;
            }
            QLineEdit:focus {
                border: 2px solid rgb(52, 152, 219);
                background-color: rgba(0, 0, 0, 90);
            }
            QLineEdit:hover {
                border: 2px solid rgb(218, 231, 237);
            }
        """)
        search_edit.hide()
        
        button_geometry = None
        
        def start_search():
            nonlocal button_geometry
            button_geometry = button.geometry()
            search_edit.setGeometry(button_geometry)
            search_edit.show()
            search_edit.setFocus()
            search_edit.selectAll()
            button.hide()
        
        def apply_search():
            text = search_edit.text().strip().lower()
            search_func(text)
            cancel_search()
        
        def cancel_search():
            search_edit.hide()
            button.show()
            search_edit.clear()
            reset_func()
        
        def on_text_changed(text):
            search_func(text.strip().lower())
        
        def on_key_press(event):
            if event.key() == QtCore.Qt.Key_Escape:
                cancel_search()
                event.accept()
            elif event.key() in (QtCore.Qt.Key_Return, QtCore.Qt.Key_Enter):
                apply_search()
                event.accept()
            else:
                QtWidgets.QLineEdit.keyPressEvent(search_edit, event)
        
        search_edit.keyPressEvent = on_key_press
        search_edit.textChanged.connect(on_text_changed)
        button.clicked.connect(start_search)
        button.setCursor(QtCore.Qt.PointingHandCursor)
        
        def on_resize():
            if search_edit.isVisible():
                search_edit.setGeometry(button.geometry())
        
        if hasattr(window, 'resizeEvent'):
            original_resize = window.resizeEvent
            def custom_resize(event):
                on_resize()
                if original_resize:
                    original_resize(event)
            window.resizeEvent = custom_resize


         # ========== НАСТРОЙКА ГОРЯЧИХ КЛАВИШ ==========
    from PyQt5.QtWidgets import QShortcut
    from PyQt5.QtGui import QKeySequence

    # Список хоткеев для каждой таблицы:
    # Добавить: Shift + C
    # Редактировать: Shift + R (или Enter)
    # Удалить: Shift + D (или Delete)
    # Поиск: Ctrl + F

    # --- Хоткеи для товаров (работают, когда фокус в таблице товаров или на кнопках вкладки) ---
    if hasattr(ui, 'Goods_table'):
        # Shift + C -> Добавить товар
        sh_good_add = QShortcut(QKeySequence("Shift+C"), ui.Goods_table)
        if hasattr(ui, 'Goods_btn_add'):
            sh_good_add.activated.connect(show_add_good_dialog)

        # Shift + R -> Редактировать товар
        sh_good_edit = QShortcut(QKeySequence("Shift+R"), ui.Goods_table)
        if hasattr(ui, 'Goods_btn_redact'):
            sh_good_edit.activated.connect(edit_selected_good)

        # Shift + D -> Удалить товар
        sh_good_del = QShortcut(QKeySequence("Shift+D"), ui.Goods_table)
        if hasattr(ui, 'Goods_btn_delete'):
            sh_good_del.activated.connect(delete_selected_good)

        # Ctrl+F -> Перевести фокус на строку поиска товаров
        if hasattr(ui, 'Goods_search_edit'):
            sh_good_search = QShortcut(QKeySequence("Ctrl+F"), ui.Goods_table)
            sh_good_search.activated.connect(ui.Goods_search_edit.setFocus)


    # --- Хоткеи для СКЛАДОВ ---
    if hasattr(ui, 'Warehouse_table'):
        # Shift + C -> Добавить склад
        sh_wh_add = QShortcut(QKeySequence("Shift+C"), ui.Warehouse_table)
        if hasattr(ui, 'Warehouse_btn_add'):
            sh_wh_add.activated.connect(show_add_warehouse_dialog)

        # Shift + R -> Редактировать склад
        sh_wh_edit = QShortcut(QKeySequence("Shift+R"), ui.Warehouse_table)
        if hasattr(ui, 'Warehouse_btn_redact'):
            sh_wh_edit.activated.connect(edit_selected_warehouse)

        # Shift + D -> Удалить склад
        sh_wh_del = QShortcut(QKeySequence("Shift+D"), ui.Warehouse_table)
        if hasattr(ui, 'Warehouse_btn_delete'):
            sh_wh_del.activated.connect(delete_selected_warehouse)

        # Ctrl+F -> Фокус на поиск складов
        if hasattr(ui, 'Warehouse_search_edit'):
            sh_wh_search = QShortcut(QKeySequence("Ctrl+F"), ui.Warehouse_table)
            sh_wh_search.activated.connect(ui.Warehouse_search_edit.setFocus)


    # --- Хоткеи для ДВИЖЕНИЙ ---
    if hasattr(ui, 'Movements_table'):
        # Shift + C -> Добавить движение
        sh_mov_add = QShortcut(QKeySequence("Shift+C"), ui.Movements_table)
        if hasattr(ui, 'Movements_btn_add'):
            sh_mov_add.activated.connect(show_add_movement_dialog)

        # Shift + D -> Удалить движение
        sh_mov_del = QShortcut(QKeySequence("Shift+D"), ui.Movements_table)
        if hasattr(ui, 'Movements_btn_delete'):
            sh_mov_del.activated.connect(delete_selected_movement)

        # Ctrl+F -> Фокус на поиск движений
        if hasattr(ui, 'Movements_search_edit'):
            sh_mov_search = QShortcut(QKeySequence("Ctrl+F"), ui.Movements_table)
            sh_mov_search.activated.connect(ui.Movements_search_edit.setFocus)


    # ========== ИНИЦИАЛИЗАЦИЯ ТАБЛИЦ ==========
    goods_table_update()
    warehouse_table_update()
    movements_table_update()


    # ========== ПОДКЛЮЧЕНИЕ КНОПОК НАВИГАЦИИ ==========
    ui.Exit_btn.clicked.connect(window.close)
    ui.Greetings_btn.clicked.connect(lambda: ui.Container_frame.setCurrentIndex(0))    
    ui.Settings_btn.clicked.connect(lambda: ui.Container_frame.setCurrentIndex(1))
    ui.Goods_btn.clicked.connect(lambda: ui.Container_frame.setCurrentIndex(2))
    ui.Warehouse_btn.clicked.connect(lambda: ui.Container_frame.setCurrentIndex(3))
    ui.Movements_btn.clicked.connect(lambda: ui.Container_frame.setCurrentIndex(4))
    ui.Fullscreen_opn.stateChanged.connect(screenmode_check)


    # ========== ПОДКЛЮЧЕНИЕ КНОПОК ДЛЯ ТОВАРОВ ==========
    if hasattr(ui, 'Goods_btn_add'):
        ui.Goods_btn_add.clicked.connect(show_add_good_dialog)
    if hasattr(ui, 'Goods_btn_redact'):
        ui.Goods_btn_redact.clicked.connect(edit_selected_good)
    if hasattr(ui, 'Goods_btn_delete'):
        ui.Goods_btn_delete.clicked.connect(delete_selected_good)


    # ========== ПОДКЛЮЧЕНИЕ КНОПОК ДЛЯ СКЛАДОВ ==========
    if hasattr(ui, 'Warehouse_btn_add'):
        ui.Warehouse_btn_add.clicked.connect(show_add_warehouse_dialog)
    if hasattr(ui, 'Warehouse_btn_redact'):
        ui.Warehouse_btn_redact.clicked.connect(edit_selected_warehouse)
    if hasattr(ui, 'Warehouse_btn_delete'):
        ui.Warehouse_btn_delete.clicked.connect(delete_selected_warehouse)


    # ========== ПОДКЛЮЧЕНИЕ КНОПОК ДЛЯ ДВИЖЕНИЙ ==========
    if hasattr(ui, 'Movements_btn_add'):
        ui.Movements_btn_add.clicked.connect(show_add_movement_dialog)
    if hasattr(ui, 'Movements_btn_delete'):
        ui.Movements_btn_delete.clicked.connect(delete_selected_movement)


    # ========== ЗАПРЕТ РЕДАКТИРОВАНИЯ ТАБЛИЦ ==========
    ui.Goods_table.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)
    
    if hasattr(ui, 'Warehouse_table'):
        ui.Warehouse_table.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)
    
    if hasattr(ui, 'Movements_table'):
        ui.Movements_table.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)


    # ========== ПОДКЛЮЧЕНИЕ ИНЛАЙН-ПОИСКА ==========

    if hasattr(ui, 'Goods_search_edit'):
        ui.Goods_search_edit.textChanged.connect(lambda t: goods_search(t.strip().lower()))
        def on_goods_escape(event):
            if event.key() == QtCore.Qt.Key_Escape:
                ui.Goods_search_edit.clear()
                goods_reset()
                event.accept()
            else:
                QtWidgets.QLineEdit.keyPressEvent(ui.Goods_search_edit, event)
        ui.Goods_search_edit.keyPressEvent = on_goods_escape

    if hasattr(ui, 'Warehouse_search_edit'):
        ui.Warehouse_search_edit.textChanged.connect(lambda t: warehouse_search(t.strip().lower()))
        
        def on_warehouse_escape(event):
            if event.key() == QtCore.Qt.Key_Escape:
                ui.Warehouse_search_edit.clear()
                warehouse_reset()
                event.accept()
            else:
                QtWidgets.QLineEdit.keyPressEvent(ui.Warehouse_search_edit, event)
        
        ui.Warehouse_search_edit.keyPressEvent = on_warehouse_escape

    if hasattr(ui, 'Movements_search_edit'):
        ui.Movements_search_edit.textChanged.connect(lambda t: movements_search(t.strip().lower()))
        def on_movements_escape(event):
            if event.key() == QtCore.Qt.Key_Escape:
                ui.Movements_search_edit.clear()
                movements_reset()
                event.accept()
            else:
                QtWidgets.QLineEdit.keyPressEvent(ui.Movements_search_edit, event)
        ui.Movements_search_edit.keyPressEvent = on_movements_escape

    if hasattr(ui, 'Goods_btn_find'):
        ui.Goods_btn_find.hide()
    if hasattr(ui, 'Warehouse_btn_find'):
        ui.Warehouse_btn_find.hide()
    if hasattr(ui, 'Movements_btn_find'):
        ui.Movements_btn_find.hide()