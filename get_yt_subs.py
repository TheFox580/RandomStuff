import csv

with open("yt/subs.txt", "w") as f:
    f.close() #Initialise file

with open("input/subscriptions.csv", newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=' ', quotechar='|')
    for row in reader:
        if len(row) > 0:
            if row[0].startswith("UC"):
                url = row[0].split(',')[1]
                with open("yt/subs.txt", "a") as f:
                    f.write(f"{url}\n")
                    f.close()
