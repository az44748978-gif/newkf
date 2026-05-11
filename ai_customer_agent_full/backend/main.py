
from fastapi import FastAPI, Request
from backend.agent import CustomerAgent
from dotenv import load_dotenv
import openai, os

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()
agent = CustomerAgent()

@app.post("/ask")
async def ask(request: Request):
    data = await request.json()
    question = data.get("question")
    if not question:
        return {"error": "请提供问题"}
    answer = agent.get_answer(question)
    return {"answer": answer}
