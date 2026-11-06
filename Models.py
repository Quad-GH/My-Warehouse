from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Float, ForeignKey, DateTime
from datetime import datetime
from Database import Base


class GoodModel(Base):
    __tablename__ = 'goods'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    article: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    type: Mapped[str] = mapped_column(String(50), nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    selling_price: Mapped[float] = mapped_column(Float)
    quantity: Mapped[int] = mapped_column(Integer, default=0, nullable=False) 
    def __init__(self, **kwargs):
        if 'price' in kwargs and 'selling_price' not in kwargs:
            kwargs['selling_price'] = kwargs['price'] * 1.15
        super().__init__(**kwargs)


class WarehouseModel(Base):
    __tablename__ = 'warehouses'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    location: Mapped[str] = mapped_column(String(200), nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable = False)


class MovementModel(Base):
    __tablename__ = 'movements'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    good_id: Mapped[int] = mapped_column(ForeignKey('goods.id'))
    warehouse_id: Mapped[int] = mapped_column(ForeignKey('warehouses.id'))
    movement_type: Mapped[str] = mapped_column(String(20))
    quantity: Mapped[int] = mapped_column(Integer)
    date: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    document: Mapped[str] = mapped_column(String(50))
