# Insert new data to demonestrate CRUD operations using python integration


from pymongo import MongoClient

# =========================
# CONNECT
# =========================
client = MongoClient("mongodb://localhost:27017/")
db = client["mobility_db"]
collection = db["trips"]

print("Connected to MongoDB!")


collection.delete_many({})

# =========================
# INSERT DATA
# =========================
trips_data = [
    {
        "trip_id": 1,
        "user": {
            "name": "John",
            "surname": "Doe",
            "birthdate": "1995-05-10",
            "country": "USA"
        },
        "start_station": {"name": "Station A"},
        "end_station": {"name": "Station B"},
        "total_cost": 5.5
    },
    {
        "trip_id": 2,
        "user": {
            "name": "Maria",
            "surname": "Rossi",
            "birthdate": "1993-08-15",
            "country": "Italy"
        },
        "start_station": {"name": "Station B"},
        "end_station": {"name": "Station C"},
        "total_cost": 6.0
    },
    {
        "trip_id": 3,
        "user": {
            "name": "Priti",
            "surname": "Sutradhar",
            "birthdate": "1998-02-20",
            "country": "Bangladesh"
        },
        "start_station": {"name": "Station A"},
        "end_station": {"name": "Station C"},
        "total_cost": 4.0
    },
    {
        "trip_id": 4,
        "user": {
            "name": "Alex",
            "surname": "Schmidt",
            "birthdate": "1992-06-15",
            "country": "Germany"
        },
        "start_station": {"name": "Station A"},
        "end_station": {"name": "Station B"},
        "total_cost": 7.5
    }
]

collection.insert_many(trips_data)
print("Inserted!")

# =========================
# READ DATA
# =========================
print("\nAll Data:")
for trip in collection.find():
    print(trip)

# =========================
# UPDATE DATA
# =========================
collection.update_one(
    {"trip_id": 4},
    {"$set": {"total_cost": 8.0}}
)
print("\nUpdated!")

# =========================
# DELETE DATA
# =========================
collection.delete_one({"trip_id": 4})
print("Deleted!")

# =========================
# FINAL CHECK
# =========================
print("\nFinal Data:")
for trip in collection.find():
    print(trip)