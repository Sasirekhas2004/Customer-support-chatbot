from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.nlp.intent import detect_intent
from app.crud import get_order_by_id, create_ticket
from app.llm.generator import generate_response
from app.models import User

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/chat")
async def chat(message: str, user_email: str = "amit@example.com", db: Session = Depends(get_db)):
    intent = detect_intent(message)
    db_context = ""
    order_id = None

    if any(c.isdigit() for c in message):
        order_id = int(''.join(filter(str.isdigit, message)))

    if intent == "order_status" and order_id:
        order = get_order_by_id(db, order_id)
        if order:
            db_context = f"Order #{order.order_id}: Status = {order.status}, Items = {order.items}"
        else:
            db_context = "No order found with that number."

    response = generate_response(message, db_context)

    if "escalate" in response.lower() or "don't know" in response.lower():
        user = db.query(User).filter(User.email == user_email).first()
        if user:
            ticket = create_ticket(db, user.user_id, message)
            response += f"\n\n[Ticket #{ticket.ticket_id}] I've escalated this to our support team."

    return {"response": response}
