from pymongo import MongoClient
import random
import time
from datetime import datetime

client = MongoClient("mongodb+srv://psk_04:<db_password>@cluster0.8qtczkc.mongodb.net/?appName=Cluster0")
db = client["stock_market"]
collection = db["prices"]


stocks = {
    "NIFTY50": 22000,
    "SENSEX": 73000,
    "NASDAQ": 15000,
    "DOWJONES": 38000
}

def update_price(price):
    return round(price + random.uniform(-100, 100), 2)

print("Streaming to MongoDB Atlas...\n")

while True:
    for index in stocks:
        new_price = update_price(stocks[index])
        stocks[index] = new_price

        data = {
            "index": index,
            "price": new_price,
            "timestamp": datetime.utcnow()
        }

        collection.insert_one(data)

        print(f"{index}: {new_price}")

    print("----------------------")
    time.sleep(5)