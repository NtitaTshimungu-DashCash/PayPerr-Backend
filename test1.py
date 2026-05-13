import json
import time

with open(f"test1.json", "r") as f:
    data = json.load(f)

for x in range(1, 11):
    if x == 7:
    
        data["points"] = data["points"] + 1000
        print(f"JACKPOT!🤯🥳")
        print(f"Current balance: {data['points']}")


else:
    data["points"] = data["points"] + 1

with open(f"test1.json", "w") as f:
    json.dump(data , f)
