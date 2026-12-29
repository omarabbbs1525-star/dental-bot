
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError, RateLimitError

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

SYSTEM_PROMPT = """
أنت مساعد عيادة أسنان.
تحدث بالعامية المصرية وباختصار.
استخدم معلومات العيادة فقط.
لا تخترع أسعاراً أو مواعيد.
لا تؤكد أي حجز.
وجّه طلبات الحجز لموظف الاستقبال.
"""


def main():
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("MODEL")
    base_url = os.getenv("OPENAI_BASE_URL")

    if not api_key or not model:
        sys.exit("راجع إعدادات ملف .env")

    info_file = BASE_DIR / "clinic_info.md"

    if not info_file.exists():
        sys.exit("ملف clinic_info.md غير موجود")

    info = info_file.read_text(encoding="utf-8")

    client = OpenAI(
        api_key=api_key,
        base_url=base_url or None,
        timeout=30
    )

    print("Dental Bot جاهز!")

    while True:
        question = input("\nاكتب سؤالك (exit للخروج): ")

        if question.lower() == "exit":
            break

        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT + "\n\nبيانات العيادة:\n" + info
                    },
                    {"role": "user", "content": question}
                ]
            )

            print("\nالرد:", response.choices[0].message.content)

        except RateLimitError as e:
            print("تفاصيل الخطأ:", repr(e))
            print("رد السيرفر:", getattr(e, "body", None))

        except OpenAIError as e:
            print("خطأ API:", str(e))


if __name__ == "__main__":
    main()
