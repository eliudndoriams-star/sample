import csv 

with open ("Cars.csv", "w", newline="") as file:
    writer= csv.writer(file)
    writer.writerow(["Brand", "Colour", "Year"])
    writer.writerow(["Ferrari", "Red", 2020])
    writer.writerow(["Lamborghini", "Blue", 2019])