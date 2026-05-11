
from sqlalchemy import Column, Integer, String, Text, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class ChatRecord(Base):
    __tablename__ = "chat_records"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_question = Column(Text)
    agent_answer = Column(Text)
    status = Column(String, default="resolved")

engine = create_engine("sqlite:///chat.db")
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(engine)
