from db.mongo import get_db

db = get_db()

result = db["users"].delete_many({
    "$or": [
        {"birth_date": {"$exists": False}},
        {"birth_place": {"$exists": False}}
    ]
})

print("Deleted:", result.deleted_count)