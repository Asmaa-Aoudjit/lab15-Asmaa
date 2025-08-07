"""
Student: Asmaa Aoudjit
Purpose: visualizing the ohio unemployment data 
08/06/2025

"""


import csv
from datetime import datetime
import matplotlib.pyplot as plt



Dates, Rates = [], []

with open("OHUR.csv") as file:
    reader = csv.reader(file)
    next(reader)  




    for row in reader:
        try:
            Dates.append(datetime.strptime(row[0], "%Y-%m-%d"))
            Rates.append(float(row[1]))
        except ValueError:
            continue  




plt.plot(Dates, Rates, color="hotpink")

plt.title("Ohio unemployment: 1976 to 2022")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate")

plt.grid(True)
plt.tight_layout()
plt.show()
