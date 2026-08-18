import json

rates = {
    "USD_BUY": "4041",
    "USD_SELL": "4061",
    "THB_BUY": "121.7",
    "THB_SELL": "122.2"
}

with open("rates.json", "w") as f:
    json.dump(rates, f, indent=4)

print("rates.json created")