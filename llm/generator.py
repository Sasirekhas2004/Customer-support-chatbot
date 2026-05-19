from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from app.rag.vector_store import retrieve
import os

os.environ["API_KEY"] = "AIzaSyA13boMRpLENpnQyg-DiZv-9DmRCUjJ2Eo"

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

prompt_template = """You are a helpful e-commerce support agent.
Use this retrieved info (if any):
{context}
User: {user_input}
Assistant:
"""
prompt = PromptTemplate.from_template(prompt_template)

def generate_response(user_input: str, db_context: str = ""):
    rag_docs = retrieve(user_input)
    context = "\n".join(rag_docs) + ("\nDB Info: " + db_context if db_context else "")
    chain = prompt | llm
    return chain.invoke({"context": context, "user_input": user_input}).content
