import csv
from datetime import date

row = [date.today().isoformat(), "EUR", 140.0, 250.0]

with open("data/rates.csv", "a", newline="") as f:
    csv.writer(f).writerow(row)

print("Added:", row)
