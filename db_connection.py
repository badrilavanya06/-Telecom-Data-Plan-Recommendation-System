# db_connection.py
from pymongo import MongoClient

# =========================
# YOUR CONNECTION STRING
# =========================
MONGO_URI = "mongodb+srv://22h41a4506lavanya:Lavanya06@cluster0.qyij1wx.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

# Database name (project name)
MONGO_DB = "Telecom-Data-Plan-Recommendation-System"

# =========================
# INIT CONNECTION
# =========================
def get_db():
    """Establish MongoDB connection and return the database object"""
    try:
        client = MongoClient(MONGO_URI)
        db = client[MONGO_DB]
        print(f"✅ Connected to MongoDB Database: {MONGO_DB}")
        return db
    except Exception as e:
        print("❌ MongoDB connection failed:", e)
        return None

# =========================
# SAMPLE USAGE
# =========================
if __name__ == "__main__":
    db = get_db()
    if db:
        # Insert a sample customer
        sample_customer = {
            "customer_id": "CUST001",
            "name": "Lavanya",
            "usage": {"data_gb": 12, "calls_min": 340, "sms": 50},
            "billing": {"plan": "Gold_499", "amount": 499}
        }
        db.customers.insert_one(sample_customer)
        print("✅ Sample customer inserted into 'customers' collection!")

        # Fetch and print customers
        print("\n📌 Customers in Database:")
        for customer in db.customers.find():
            print(customer)
