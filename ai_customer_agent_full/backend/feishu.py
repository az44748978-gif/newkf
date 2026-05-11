
import requests, os
FEISHU_WEBHOOK = os.getenv("FEISHU_WEBHOOK")

def send_feishu_message(text):
    data = {"msg_type": "text", "content": {"text": text}}
    requests.post(FEISHU_WEBHOOK, json=data)
