from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    email = Column(String(255), unique=True, index=True)
    orders = relationship("Order", back_populates="user")
    tickets = relationship("Ticket", back_populates="user")

class Order(Base):
    __tablename__ = "orders"
    order_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    status = Column(String(50))
    items = Column(String(500))
    date = Column(DateTime, default=datetime.utcnow)
    user = relationship("User", back_populates="orders")

class Ticket(Base):
    __tablename__ = "tickets"
    ticket_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    issue_description = Column(String(1000))
    date = Column(DateTime, default=datetime.utcnow)
    user = relationship("User", back_populates="tickets")
