
import json
import openai
from fuzzywuzzy import process
from backend.models import SessionLocal, ChatRecord

class CustomerAgent:
    def __init__(self, faq_path="data/faq.json", threshold=70):
        with open(faq_path, "r", encoding="utf-8") as f:
            self.faq = json.load(f)
        self.threshold = threshold

    def get_answer(self, question: str):
        faq_keys = list(self.faq.keys())
        best_match, score = process.extractOne(question, faq_keys)
        session = SessionLocal()
        if score >= self.threshold:
            answer = self.faq[best_match]
        else:
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": question}]
            )
            answer = response.choices[0].message.content

        record = ChatRecord(user_question=question, agent_answer=answer, status="resolved" if score>=self.threshold else "pending")
        session.add(record)
        session.commit()
        session.close()
        return answer
