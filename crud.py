from sqlalchemy.orm import Session
from app.models import User, Order, Ticket

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def get_order_by_id(db: Session, order_id: int):
    return db.query(Order).filter(Order.order_id == order_id).first()

def create_ticket(db: Session, user_id: int, issue: str):
    ticket = Ticket(user_id=user_id, issue_description=issue)
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket
