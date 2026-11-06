from Database import session_maker
from Models import GoodModel, WarehouseModel, MovementModel


# ========== ТОВАРЫ ==========

def add_good(article, name, type_, price, quantity=0):
    with session_maker() as session:
        existing = session.query(GoodModel).filter_by(article=article).first()
        if existing:
            raise ValueError(f"Товар с артикулом '{article}' уже существует!")
        new_good = GoodModel(article=article, name=name, type=type_, price=price, quantity=quantity)
        session.add(new_good)
        session.commit()
        return True
    

def update_good(good_id, article, name, type_, price):
    with session_maker() as session:
        good = session.query(GoodModel).filter_by(id=good_id).first()
        if not good:
            raise ValueError(f"Товар с ID {good_id} не найден!")
        good.article = article
        good.name = name
        good.type = type_
        good.price = price
        good.selling_price = price * 1.15
        session.commit()
        return good
    

def delete_good(good_id):
    with session_maker() as session:
        good = session.query(GoodModel).filter_by(id=good_id).first()
        if good:
            session.delete(good)
            session.commit()
            return True
        return False


# ========== СКЛАДЫ ==========

def add_warehouse(name, location, phone):
    with session_maker() as session:
        new_warehouse = WarehouseModel(name=name, location=location, phone=phone)
        session.add(new_warehouse)
        session.commit()
        return True
    

def update_warehouse(warehouse_id, name, location, phone):
    with session_maker() as session:
        warehouse = session.query(WarehouseModel).filter_by(id=warehouse_id).first()
        if not warehouse:
            raise ValueError(f"Склад с ID {warehouse_id} не найден!")
        warehouse.name = name
        warehouse.location = location
        warehouse.phone = phone
        session.commit()
        return warehouse
    

def delete_warehouse(warehouse_id):
    with session_maker() as session:
        warehouse = session.query(WarehouseModel).filter_by(id=warehouse_id).first()
        if warehouse:
            session.delete(warehouse)
            session.commit()
            return True
        return False


# ========== ДВИЖЕНИЯ ==========  

def get_movements_with_details():
    with session_maker() as session:
        return session.query(
            MovementModel.id,
            MovementModel.good_id,
            GoodModel.name.label('good_name'),
            MovementModel.warehouse_id,
            WarehouseModel.name.label('warehouse_name'),
            MovementModel.movement_type,
            MovementModel.quantity,
            MovementModel.date,
            MovementModel.document
        ).join(GoodModel, MovementModel.good_id == GoodModel.id)\
         .join(WarehouseModel, MovementModel.warehouse_id == WarehouseModel.id)\
         .order_by(MovementModel.date.desc()).all()
    

def add_movement(good_id, warehouse_id, movement_type, quantity, document, date=None):
    with session_maker() as session:
        good = session.query(GoodModel).filter_by(id=good_id).first()
        if not good:
            raise ValueError(f"Товар с ID {good_id} не найден!")
        
        if movement_type == 'outcome' and good.quantity < quantity:
            raise ValueError(f"Недостаточное количество товара! Доступно: {good.quantity} шт.")
        
        from datetime import datetime
        movement_date = datetime.strptime(date, "%d.%m.%Y %H:%M") if date else datetime.now()
        
        new_movement = MovementModel(
            good_id=good_id,
            warehouse_id=warehouse_id,
            movement_type=movement_type,
            quantity=quantity,
            document=document,
            date=movement_date
        )
        session.add(new_movement)
        
        if movement_type == 'income':
            good.quantity += quantity
        else:
            good.quantity -= quantity
        session.commit()
        return new_movement
    

def delete_movement(movement_id):
    with session_maker() as session:
        movement = session.query(MovementModel).filter_by(id=movement_id).first()
        if movement:
            session.delete(movement)
            session.commit()
            return True
        return False
    

def get_goods_for_combo():
    with session_maker() as session:
        return session.query(GoodModel.id, GoodModel.name, GoodModel.article).all()
    

def get_warehouses_for_combo():
    with session_maker() as session:
        return session.query(WarehouseModel.id, WarehouseModel.name).all()