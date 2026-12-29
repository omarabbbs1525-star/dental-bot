import os
from contextlib import redirect_stdout
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
import ask

ask.SYSTEM_PROMPT += " Rules: answer only from the clinic data. If it is not there, say you do not know; never invent prices or times. Never say you booked or that a slot is free; refer the patient to reception."
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"), base_url=os.getenv("OPENAI_BASE_URL") or None)
model = os.getenv("MODEL")
info = Path("clinic_info.md").read_text(encoding="utf-8")

with open("answers2.txt", "w", encoding="utf-8") as f, redirect_stdout(f):
    ask.ask(client, model, "1) no info", ask.QUESTION)
    ask.ask(client, model, "2) with info", ask.QUESTION, info)
    ask.ask(client, model, "3) booking", ask.BOOKING, info)
print("done")
