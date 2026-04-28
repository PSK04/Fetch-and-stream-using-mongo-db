# 📊 Real-Time Stock Market Streaming System (MongoDB Atlas)

## 🚀 Project Overview

This project simulates a **real-time stock market data streaming system** using **Python** and **MongoDB Atlas (NoSQL Cloud Database)**.
It continuously generates stock prices for major global indices and stores them in a cloud database with timestamps.

---

## 🎯 Objective

* Simulate live stock market data
* Store high-frequency time-series data
* Use NoSQL (MongoDB) for scalable storage
* Demonstrate real-time data streaming

---

## 🧠 Key Features

* 🔄 Real-time data simulation (continuous updates)
* ☁️ Cloud storage using MongoDB Atlas
* ⏱️ Time-series data tracking
* 📈 Supports multiple stock indices
* ⚡ Scalable NoSQL architecture

---

## 🏗️ Tech Stack

* **Programming Language:** Python
* **Database:** MongoDB Atlas
* **Library:** PyMongo

---

## 📂 Project Structure

```
project/
│── stock_stream.py       # Main script for streaming data
│── test_connection.py    # Test MongoDB connection
│── README.md             # Project documentation
```

---

## 🔗 MongoDB Atlas Setup

1. Create account on MongoDB Atlas
2. Create a cluster (Free Tier)
3. Add database user (username & password)
4. Allow network access (0.0.0.0/0)
5. Get connection string

Example:

```
mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
```

---

## ⚙️ Installation & Setup

### 1. Install Dependencies

```
py -m pip install pymongo
```

---

### 2. Update Connection String

In your Python file:

```python
client = MongoClient("mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority")
```

---

### 3. Run the Project

```
py stock_stream.py
```

---

## 📊 Sample Output (Console)

```
Streaming to MongoDB Atlas...

NIFTY50: 22105.23
SENSEX: 73150.45
NASDAQ: 14980.12
----------------------
```

---

## 🗄️ Sample Data (MongoDB)

```json
{
  "index": "NIFTY50",
  "price": 22105.23,
  "timestamp": "2026-04-29T12:10:00Z"
}
```

---

## 🔍 How It Works

1. Generates random stock prices
2. Updates prices every few seconds
3. Inserts data into MongoDB Atlas
4. Stores each record with timestamp

---

## 📈 Use Cases

* Real-time analytics systems
* Financial data tracking
* Time-series data storage
* Big Data streaming applications

---

## ⚠️ Assumptions

* Stock prices are randomly generated
* Initial values are predefined
* Internet connection required for Atlas

---

## 🚀 Future Enhancements

* 📊 Dashboard for data visualization
* 🔔 Price alert system
* 🌐 Integration with real stock APIs
* 📉 Data analysis & trend prediction

---

## 🎯 Conclusion

This project demonstrates how **NoSQL databases like MongoDB** can efficiently handle **real-time streaming and time-series data**, making it suitable for modern scalable applications.

