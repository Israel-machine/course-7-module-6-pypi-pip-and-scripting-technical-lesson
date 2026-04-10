# Entry script that should call the reporting logic from lib/report_generator.py
import csv
from datetime import datetime

filename = f"report_{datetime.now().strftime('%Y%m%d')}.csv"
with open(filename, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID","Status"])
    writer.writerow([1, "Complete"])
         