import time
from datetime import datetime

print("Welcome to Appointment Reminder Bot")

name = input("Enter your name: ")
date_input = input("Enter appointment date (YYYY-MM-DD): ")
time_input = input("Enter appointment time (HH:MM in 24hr format): ")

appointment_datetime = datetime.strptime(date_input + " " + time_input, "%Y-%m-%d %H:%M")

print("\nAppointment Saved!")
print("Waiting for reminder...")

while True:
    now = datetime.now()
    
    if now >= appointment_datetime:
        print("\n🔔 Reminder!")
        print(f"Hello {name}, you have an appointment now!")
        break
    
    time.sleep(30)