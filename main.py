import csv
import logging

logging.basicConfig(filename="monitor.log")
good = []
reader = csv.DictReader(open("month.csv"))
for row in reader:
    try:
        row["temp"] = float(row["temp"])
        row["vib"] = float(row["vib"])
        good.append(row)
    except ValueError as reason:
        logging.warning("line %s: %s",
                        reader.line_num, reason)

print(len(good), "good readings")
print(open("monitor.log").read())
