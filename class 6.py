Cars=["Toyota","Reliable","Fast",
      "\nMercedes","Expensive","Fast",
      "\nBMW","Agressive","Faster",]

file=open("Notes.txt", "w")
file.writelines(Cars)
file.close()

