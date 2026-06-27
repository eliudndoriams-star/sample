import csv
with open("Hikes.csv", "a", newline="") as file:
    writer=csv.writer(file)
    writer.writerow(["Distance", "Terrain", "Weather"])
    writer.writerow([4000,"Rocky","Calm"])
