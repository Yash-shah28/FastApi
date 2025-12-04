from pydantic import BaseModel

class chatbotBase(BaseModel):
    input_text: str
    
    
class chatbotCreate(chatbotBase):
    pass


class chatbot(chatbotBase):
    output_text: str

    class Config:
        from_attributes = True

