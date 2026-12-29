import requests

url = "http://127.0.0.1:8000/booking"

name = input("اسم المريض: ")
day = input("يوم الحجز: ")
time = input("الساعة: ")

try:
    r = requests.post(url, json={
        "name": name,
        "day": day,
        "time": time
    })
    print(r.json())
except Exception as e:
    print("Error:", e)