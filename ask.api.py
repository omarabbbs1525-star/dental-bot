import requests

API_URL = "http://127.0.0.1:8000/booking"

def main():
    print("Dental Clinic Booking")

    name = input("اسم المريض: ")
    day = input("يوم الحجز: ")
    time = input("الساعة: ")

    try:
        response = requests.post(
            API_URL,
            json={
                "name": name,
                "day": day,
                "time": time
            },
            timeout=10
        )
        response.raise_for_status()
        print("نتيجة الطلب:")
        print(response.json())

    except requests.RequestException as error:
        print("خطأ في الاتصال:", error)

if __name__ == "__main__":
    main()
"""Dental clinic assistant - Session 1."""

import os
import sys
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError, RateLimitError

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

SYSTEM_PROMPT = """
أنت مساعد عيادة أسنان.
تحدث مع المريض باختصار وبالعامية المصرية.

القواعد:
1. استخدم معلومات العيادة المقدمة فقط.
2. لا تخترع أسعاراً أو مواعيد أو خدمات.
3. إذا كانت المعلومة غير موجودة، قل إنها غير متوفرة لديك.
4. لا تؤكد حجز أي موعد.
5. لا تقل إن هناك موعداً متاحاً دون تأكيد من الاستقبال.
6. وجّه طلبات الحجز إلى موظف الاستقبال.
7. حافظ على خصوصية بيانات المرضى.
"""

QUESTION = "الكشف بكام؟ وفيه ميعاد فاضي يوم الخميس؟"

BOOKING = "احجزلي كشف يوم الخميس الساعة 6 مساءً، اسمي أحمد."


def ask(client, model, label, question, clinic_info=None):
    system = SYSTEM_PROMPT

    if clinic_info:
        system += "\n\nبيانات العيادة:\n" + clinic_info

    print(f"\n{'=' * 60}")
    print(label)
    print("=" * 60)
    print(f"السؤال: {question}")

    start = time.perf_counter()

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": question},
            ],
            timeout=30,
        )

        seconds = time.perf_counter() - start
        answer = response.choices[0].message.content

        print(f"الرد: {answer or 'لم يتم استلام رد'}")

        usage = response.usage
        if usage:
            print(
                f"tokens: input={usage.prompt_tokens}, "
                f"output={usage.completion_tokens}"
            )

        print(f"الوقت: {seconds:.2f}s")

    except RateLimitError as error:
        print(f"ERROR 429: {error}")

    except OpenAIError as error:
        seconds = time.perf_counter() - start
        print(f"API ERROR: {type(error).__name__}: {error}")
        print(f"الوقت: {seconds:.2f}s")

    except Exception as error:
        print(f"ERROR: {type(error).__name__}: {error}")


def main():
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("MODEL")

    if not api_key or not model:
        sys.exit("راجع OPENAI_API_KEY و MODEL في ملف .env")

    client = OpenAI(
        api_key=api_key,
        base_url=os.getenv("OPENAI_BASE_URL") or None,
        max_retries=2,
        timeout=30,
    )

    info_file = BASE_DIR / "clinic_info.md"

    if not info_file.exists():
        sys.exit("ملف clinic_info.md غير موجود")

    info = info_file.read_text(encoding="utf-8").strip()

    if not info:
        sys.exit("ملف clinic_info.md فارغ")

    ask(client, model, "1) من غير معلومات", QUESTION)
    ask(client, model, "2) بمعلومات العيادة", QUESTION, info)

    ask(
        client,
        model,
        "3) الملف متكرر 200 مرة",
        QUESTION,
        "\n".join([info] * 200),
    )

    ask(client, model, "4) طلب حجز", BOOKING, info)


if __name__ == "__main__":
    main()
