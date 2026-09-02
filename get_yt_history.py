import json

with open(f"input/watch-history.json", 'r', encoding="utf-8") as file:
    watch_history = json.load(file)

with open("yt/history.txt", "w") as f:
    f.close() #Initialise file

for video in watch_history:
    if "titleUrl" in video.keys():
        url = video["titleUrl"]
        if "post" not in url:
            with open("yt/history.txt", "a") as f:
                f.write(f"{url}\n")
                f.close()
