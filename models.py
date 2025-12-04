from db import Base
from sqlalchemy import Column, Integer, String  # type: ignore


class Chatbot(Base):
    __tablename__ = "chatbot"
    id = Column(Integer, primary_key=True, index=True)
    input_text = Column(String, nullable=False)
    output_text = Column(String, nullable=False)
    