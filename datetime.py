from datetime import datetime

text = input("Enter date in YYYY-MM-DD format: ")

dt = datetime.strptime(text, "%Y-%M-%d")
print(dt)
dtn = datetime.now()

dtt = dtn.date() - dt.date()

print(f"{text}-დან გავიდა {dtt.days} დღე")



d = datetime(2025, 11, 20)
t = datetime(2025, 11, 20, 22, 10)
dt = datetime(2025, 11, 20, 22, 10)

print(d)
print(t)
print(dt)

now = datetime.now()

print(now.strftime("%d/%m/%Y" ))

text = "2025-11-20 22:30"
dt = datetime.strptime(text, "%Y-%m-%d %H:%M")
print(dt)

now = datetime.now()
days=now.day
month=now.month
year=now.year
d = datetime(2025, 5, 13, 10, 30, 0)
print(d)
d1 = datetime(2025, 2, 2)
d2 = datetime(2025, 2, 2)
print(d1 , d2)  # True

print(f"Today's date is: {days}/{month}/{year}")
