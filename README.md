# Dental Bot 🦷
## مساعد عيادة الابتسامة للأسنان

مشروع مساعد ذكي لعيادة أسنان، يهدف إلى الرد على استفسارات المرضى باستخدام الذكاء الاصطناعي وبيانات العيادة.

## Features
- الرد على أسئلة المرضى باللغة العربية.
- استخدام بيانات العيادة فقط.
- عرض أسعار الخدمات.
- توضيح مواعيد العمل.
- عدم اختراع أسعار أو مواعيد.
- عدم تأكيد الحجوزات تلقائياً.
- توجيه طلبات الحجز إلى موظف الاستقبال.
- التعامل مع أخطاء API.

## Clinic Information

### Working Hours
- Saturday to Wednesday: 4 PM - 10 PM
- Thursday: 4 PM - 8 PM
- Friday: Closed

### Services and Prices
- Consultation: 250 EGP
- Teeth Cleaning: 500 EGP
- Normal Filling: 600 - 900 EGP
- Root Canal: 1500 - 2500 EGP
- Tooth Extraction: 400 - 800 EGP

### Address
12 شارع المثال، الدور التاني

## Project Files
- ask.py: Main assistant and tests.
- ask_v2.py: Second version of the tests.
- clinic_info.md: Clinic information.
- answers2.txt: Test results.
- requirements.txt: Python dependencies.
- README.md: Project documentation.

## Requirements
- Python 3.10 or newer.
- Gemini API Key.
- Internet connection.

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file:

```env
OPENAI_API_KEY=YOUR_GEMINI_API_KEY
OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
MODEL=YOUR_AVAILABLE_GEMINI_MODEL
```

Never share your API key publicly.

## Run the Project

Run the first version:

```bash
python ask.py
```

Run the second version:

```bash
python ask_v2.py
```

## Booking Policy

The assistant cannot access available appointment slots or register bookings.

All appointments must be confirmed by the clinic receptionist.

## Error Handling

The project handles API errors, including rate limits (429).

## Disclaimer

This is an educational demonstration project.
Clinic information is experimental and used for testing.

---
Dental Bot Project
