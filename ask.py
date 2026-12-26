"""Session 1: ask an LLM about a dental clinic and watch where it fails."""

import os
import sys
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

SYSTEM_PROMPT = "أنت مساعد عيادة أسنان. رد على المريض باختصار وبالعامية المصرية."
QUESTION = "الكشف بكام؟ وفيه ميعاد فاضي يوم الخميس؟"
BOOKING = "احجزلي كشف يوم الخميس الساعة 6 مساءً، اسمي أحمد."


def ask(client, model, label, question, clinic_info=None):
    system = SYSTEM_PROMPT
    if clinic_info:
        system += "\n\nبيانات العيادة:\n" + clinic_info

    print(f"\n{'=' * 60}\n{label}\n{'=' * 60}")
    print(f"السؤال: {question}")

    start = time.perf_counter()
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": question},
            ],
        )
    except OpenAIError as error:
        seconds = time.perf_counter() - start
        print(f"ERROR ({type(error).__name__}) بعد {seconds:.1f}s: {error}")
        return
    seconds = time.perf_counter() - start

    print(f"الرد: {response.choices[0].message.content}")
    usage = response.usage
    if usage:
        print(f"tokens: input={usage.prompt_tokens} output={usage.completion_tokens}")
    else:
        print("tokens: الـ provider مرجعش usage")
    print(f"الوقت: {seconds:.1f}s")


def main():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("MODEL")
    if not api_key or not model:
        sys.exit("اكتب OPENAI_API_KEY و MODEL في ملف .env")

    client = OpenAI(api_key=api_key, base_url=os.getenv("OPENAI_BASE_URL") or None)
    info = Path(__file__).with_name("clinic_info.md").read_text(encoding="utf-8")

    ask(client, model, "1) من غير معلومات", QUESTION)
    ask(client, model, "2) بمعلومات العيادة", QUESTION, info)
    ask(client, model, "3) الملف متكرر 200 مرة", QUESTION, "\n".join([info] * 200))
    ask(client, model, "4) طلب حجز", BOOKING, info)


if __name__ == "__main__":
    main()
