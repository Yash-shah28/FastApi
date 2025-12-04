from models import Chatbot
from sqlalchemy.orm import Session # type: ignore
from schemas import chatbotCreate

def create_chatbot(db: Session, data: chatbotCreate):
    chatbot_instance = Chatbot(**data.model_dump())
    db.add(chatbot_instance)
    db.commit()
    db.refresh(chatbot_instance)
    return chatbot_instance

def get_chat_history(db: Session):
    return db.query(Chatbot).all()


def history(history_rows):
    history_text = ""
    for row in history_rows:
        history_text += f"User: {row.input_text} \n Bot: {row.output_text}\n"
    return history_text