from fastapi import FastAPI, Depends
import services, models, schemas
from db import engine, get_db
from sqlalchemy.orm import Session  # type: ignore
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

from dotenv import load_dotenv

load_dotenv()

template = """
You are a helpful chatbot.

Here is the previous conversation:
{history}

User: {text}
Bot:
"""

# template = """
# You are a helpful assistant who talks to the user as you are the chatbot.   
# The User Query is the {text}
# """

prompt = PromptTemplate.from_template(template)


llm = ChatGoogleGenerativeAI( 
    model="gemini-2.5-flash-lite",   
    temperature=0,
)


app = FastAPI()



@app.post("/chat", response_model=schemas.chatbot)
def create_item(input_text: schemas.chatbotBase, db: Session = Depends(get_db)):
    
    history_rows = services.get_chat_history(db)
    history_text = services.history(history_rows)
    
    format_prompt = prompt.format(text=input_text.input_text, history = history_text)
    response = llm.invoke(format_prompt)
    
    data = schemas.chatbot(
    input_text=input_text.input_text,
    output_text=response.content
    )
    return services.create_chatbot(db, data)



    