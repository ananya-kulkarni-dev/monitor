import csv

good = []
reader = csv.DictReader(open("month.csv"))
for row in reader:
    row["temp"] = float(row["temp"])
    row["vib"] = float(row["vib"])
    good.append(row)

print(len(good), "good readings")
